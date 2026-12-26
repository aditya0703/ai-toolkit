#!/usr/bin/env python3
"""Check work/tasks/*.md and generate work/BOARD.md. Standard library only.

    board.py                     check, then write work/BOARD.md
    board.py --check             check only, exit 1 on errors or a stale board
    board.py new "Title" ...     create the next task file
"""
from __future__ import annotations

import argparse
import datetime
import fnmatch
import re
import sys
from pathlib import Path

STATUSES = ["todo", "in_progress", "in_review", "changes_requested", "blocked", "done", "dropped"]
ACTIVE = {"in_progress", "in_review", "changes_requested"}
REQUIRED = ["id", "title", "status", "owner", "reviewer"]


def split_list(text: str) -> list[str]:
    return [p.strip().strip("\"'") for p in text.strip()[1:-1].split(",") if p.strip()]


def parse(path: Path) -> dict:
    """Read the small frontmatter subset that task files use."""
    text = path.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n?(.*)", text, re.S)
    if not match:
        return {"file": path, "errors": ["no frontmatter"]}
    task: dict = {"file": path, "errors": [], "depends_on": [], "paths": [], "body": match[2]}
    for line in match[1].splitlines():
        field = re.match(r"([a-z_]+):\s*(.*?)(?:\s+#.*)?$", line)
        if not field or line[0].isspace():
            continue
        key, value = field[1], field[2].strip()
        if value.startswith("[") and value.endswith("]"):
            task[key] = split_list(value)
        else:
            task[key] = value.strip("\"'")
    block = match[1].split("acceptance:", 1)
    task["criteria"] = re.findall(r"\bid:\s*(AC\d+)", block[1]) if len(block) == 2 else []
    task["evidence"] = set(re.findall(r"\bac:\s*(AC\d+)", task["body"]))
    return task


def base(pattern: str) -> str:
    return re.split(r"[*?\[]", pattern, maxsplit=1)[0]


def overlaps(a: str, b: str) -> bool:
    if fnmatch.fnmatch(a, b) or fnmatch.fnmatch(b, a):
        return True
    left, right = base(a), base(b)
    wild_a, wild_b = left != a, right != b
    if wild_a and wild_b:
        return left.startswith(right) or right.startswith(left)
    return False


def cycle(tasks: dict) -> list[str]:
    state: dict[str, int] = {}

    def visit(node: str, trail: list[str]) -> list[str]:
        if state.get(node) == 1:
            return trail[trail.index(node):] + [node]
        if state.get(node) == 2 or node not in tasks:
            return []
        state[node] = 1
        for dep in tasks[node]["depends_on"]:
            found = visit(dep, trail + [node])
            if found:
                return found
        state[node] = 2
        return []

    for tid in tasks:
        found = visit(tid, [])
        if found:
            return found
    return []


def check(items: list[dict]) -> tuple[list[str], list[str]]:
    errors, warnings, tasks = [], [], {}
    for t in items:
        name = t["file"].name
        errors += [f"{name}: {e}" for e in t["errors"]]
        if t["errors"]:
            continue
        errors += [f"{name}: missing {f}" for f in REQUIRED if not t.get(f)]
        tid, status = t.get("id", ""), t.get("status", "")
        if not re.fullmatch(r"T-\d{4}", tid) or not name.startswith(tid + "-"):
            errors.append(f"{name}: id {tid!r} does not match the file name")
        if tid in tasks:
            errors.append(f"{name}: duplicate id {tid}")
        if status not in STATUSES:
            errors.append(f"{name}: unknown status {status!r}")
        if not t["criteria"]:
            errors.append(f"{name}: no acceptance criteria")
        if status == "done":
            missing = [c for c in t["criteria"] if c not in t["evidence"]]
            if missing:
                errors.append(f"{name}: done without evidence for {', '.join(missing)}")
        if status == "blocked" and not t.get("blocked_on"):
            errors.append(f"{name}: blocked without blocked_on")
        if t.get("owner") and t.get("owner") == t.get("reviewer"):
            warnings.append(f"{name}: owner and reviewer are both {t['owner']}")
        tasks[tid] = t
    for tid, t in tasks.items():
        for dep in t["depends_on"]:
            if dep not in tasks:
                errors.append(f"{t['file'].name}: depends on unknown {dep}")
            elif t["status"] in ACTIVE | {"done"} and tasks[dep]["status"] not in ("done", "dropped"):
                errors.append(f"{t['file'].name}: {t['status']} but {dep} is {tasks[dep]['status']}")
    loop = cycle(tasks)
    if loop:
        errors.append("dependency cycle: " + " > ".join(loop))
    active = [t for t in tasks.values() if t["status"] in ACTIVE]
    for i, a in enumerate(active):
        for b in active[i + 1:]:
            shared = [f"{p} / {q}" for p in a["paths"] for q in b["paths"] if overlaps(p, q)]
            if shared:
                errors.append(f"{a['id']} and {b['id']} are both active on {shared[0]}")
    return errors, warnings


def render(items: list[dict]) -> str:
    tasks = {t["id"]: t for t in items if t.get("id")}
    count = {s: sum(t.get("status") == s for t in tasks.values()) for s in STATUSES}
    live = len(tasks) - count["dropped"]
    out = ["# Work Board", "", f"**{count['done']}/{live} done | {count['blocked']} blocked**", "",
           "Generated by `board.py` from `work/tasks/`. Do not edit by hand.", "",
           "| Status | Count |", "|---|---:|"]
    out += [f"| {s} | {n} |" for s, n in count.items()]

    def section(title: str, rows: list[str]) -> None:
        out.extend(["", f"## {title}", "", *(rows or ["None."])])

    def link(t: dict) -> str:
        return f"[{t['id']}](tasks/{t['file'].name}) {t['title']}"

    finished = {i for i, t in tasks.items() if t["status"] in ("done", "dropped")}
    waiting = lambda t: [d for d in t["depends_on"] if d not in finished]
    order = sorted(tasks.values(), key=lambda t: t["id"])
    section("Blocked", [f"- {link(t)}: {t.get('blocked_on', 'no reason given')}" for t in order if t["status"] == "blocked"])
    section("In progress", [f"- {link(t)} ({t['status']}, {t['owner']})" for t in order if t["status"] in ACTIVE])
    section("Ready", [f"- {link(t)} ({t['owner']})" for t in order if t["status"] == "todo" and not waiting(t)])
    section("Waiting", [f"- {link(t)}: needs {', '.join(waiting(t))}" for t in order if t["status"] == "todo" and waiting(t)])
    section("Done", [f"- {link(t)}" for t in order if t["status"] == "done"])
    return "\n".join(out) + "\n"


def create(root: Path, args: argparse.Namespace) -> Path:
    folder = root / "tasks"
    folder.mkdir(parents=True, exist_ok=True)
    numbers = [int(m[1]) for p in folder.glob("T-*.md") if (m := re.match(r"T-(\d{4})", p.name))]
    tid = f"T-{max(numbers, default=0) + 1:04d}"
    slug = re.sub(r"[^a-z0-9]+", "-", args.title.lower()).strip("-")[:50]
    template = Path(__file__).resolve().parent.parent / "assets" / "task.md"
    title = args.title.replace('"', "'")
    text = template.read_text(encoding="utf-8").format(
        id=tid, title=f'"{title}"' if re.search(r"[:#]", title) else title, phase=args.phase,
        owner=args.owner, reviewer=args.reviewer, depends=", ".join(args.depends_on),
        paths=", ".join(f'"{p}"' for p in args.paths), today=datetime.date.today().isoformat())
    path = folder / f"{tid}-{slug}.md"
    path.write_text(text, encoding="utf-8")
    return path


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", type=Path, default=Path("work"), help="folder that holds tasks/ (default: work)")
    ap.add_argument("--check", action="store_true", help="write nothing, exit 1 on errors or a stale board")
    sub = ap.add_subparsers(dest="command")
    new = sub.add_parser("new", help="create a task")
    new.add_argument("title")
    new.add_argument("--owner", default="implementer")
    new.add_argument("--reviewer", default="code-reviewer")
    new.add_argument("--phase", default="1")
    new.add_argument("--depends-on", nargs="*", default=[])
    new.add_argument("--paths", nargs="*", default=[])
    args = ap.parse_args(argv)
    if args.command == "new":
        print(create(args.root, args))
        return 0
    files = sorted((args.root / "tasks").glob("*.md"))
    if not files:
        print(f"no tasks in {args.root / 'tasks'}")
        return 1
    items = [parse(f) for f in files]
    errors, warnings = check(items)
    for line in warnings:
        print("warning:", line)
    for line in errors:
        print("error:", line)
    board = args.root / "BOARD.md"
    if not errors:
        text = render(items)
        if args.check:
            if not board.exists() or board.read_text(encoding="utf-8") != text:
                errors.append("stale")
                print("error: BOARD.md is out of date. Run board.py.")
        else:
            board.write_text(text, encoding="utf-8")
    print(f"{len(items)} tasks, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
