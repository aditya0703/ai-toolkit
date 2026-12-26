#!/usr/bin/env python3
"""Copy packs into a project so Copilot or Claude Code finds them. No CLI and no packages needed.

    python3 tools/install.py ~/code/my-app                              # core, for Copilot
    python3 tools/install.py ~/code/my-app --packs core field-engineering
    python3 tools/install.py ~/code/my-app --packs all --tool claude
    python3 tools/install.py --user --packs core                        # every project, Copilot CLI or Claude Code
    python3 tools/install.py ~/code/my-app --remove

--tool copilot  .github/skills and .github/agents
--tool claude   .claude/skills and .claude/agents (Copilot CLI and VS Code read these too)

Files you changed after installing are kept. Use --force to replace them.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ".ai-toolkit.json"


def packs() -> list[str]:
    return sorted(p.name for p in (ROOT / "plugins").iterdir() if (p / ".claude-plugin" / "plugin.json").exists())


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()[:16]


def plan(chosen: list[str], tool: str) -> dict[str, Path]:
    """Map each destination, relative to the config folder, to its source file."""
    files: dict[str, Path] = {}
    for pack in chosen:
        base = ROOT / "plugins" / pack
        for src in sorted((base / "skills").rglob("*")):
            if src.is_file() and "__pycache__" not in src.parts:
                files[f"skills/{src.relative_to(base / 'skills').as_posix()}"] = src
        for src in sorted((base / "agents").glob("*.md")) if (base / "agents").exists() else []:
            files[f"agents/{src.stem}{'.agent.md' if tool == 'copilot' else '.md'}"] = src
    return files


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("target", nargs="?", type=Path, help="project folder")
    ap.add_argument("--packs", nargs="+", default=["core"], help=f"all, or any of: {', '.join(packs())}")
    ap.add_argument("--tool", choices=["copilot", "claude"], default="copilot")
    ap.add_argument("--user", action="store_true", help="install for yourself instead of one project")
    ap.add_argument("--remove", action="store_true", help="remove what this script installed")
    ap.add_argument("--force", action="store_true", help="replace files that were changed or not installed by this script")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args(argv)
    if bool(args.target) == args.user:
        ap.error("give a project folder or --user, not both")
    if args.user:
        base = Path.home() / (".copilot" if args.tool == "copilot" else ".claude")
    else:
        target = args.target.expanduser().resolve()
        if not target.is_dir():
            ap.error(f"{target} is not a folder")
        base = target / (".github" if args.tool == "copilot" else ".claude")
    chosen = packs() if "all" in args.packs else args.packs
    unknown = [p for p in chosen if p not in packs()]
    if unknown:
        ap.error(f"unknown pack: {', '.join(unknown)}")

    record = base / MANIFEST
    old = json.loads(record.read_text(encoding="utf-8"))["files"] if record.exists() else {}
    wanted = {} if args.remove else plan(chosen, args.tool)
    if not args.remove and old:
        previous = json.loads(record.read_text(encoding="utf-8")).get("packs", [])
        chosen = sorted(set(chosen) | {p for p in previous if p in packs()})
        wanted = plan(chosen, args.tool)
    new, kept, wrote, removed = {}, [], 0, 0

    for rel, src in wanted.items():
        dst, data = base / rel, src.read_bytes()
        current = digest(dst.read_bytes()) if dst.exists() else None
        if current and current != digest(data) and current != old.get(rel) and not args.force:
            kept.append(rel)
            if rel in old:
                new[rel] = old[rel]
            continue
        new[rel] = digest(data)
        if current != digest(data):
            wrote += 1
            if not args.dry_run:
                dst.parent.mkdir(parents=True, exist_ok=True)
                dst.write_bytes(data)
                dst.chmod(src.stat().st_mode & 0o777)
    for rel, was in old.items():
        dst = base / rel
        if rel in wanted or not dst.exists():
            continue
        if digest(dst.read_bytes()) != was and not args.force:
            kept.append(rel)
            continue
        removed += 1
        if not args.dry_run:
            dst.unlink()
            parent = dst.parent
            while parent != base and not any(parent.iterdir()):
                parent.rmdir()
                parent = parent.parent
    if not args.dry_run:
        if new:
            base.mkdir(parents=True, exist_ok=True)
            record.write_text(json.dumps({"packs": chosen, "files": new}, indent=1) + "\n", encoding="utf-8")
        elif record.exists():
            record.unlink()
    label = "would write" if args.dry_run else "wrote"
    print(f"{base}: {label} {wrote}, removed {removed}, kept {len(kept)} changed by you")
    for rel in kept:
        print(f"  kept {rel}")
    if not args.remove:
        print("packs: " + ", ".join(chosen))
    return 0


if __name__ == "__main__":
    sys.exit(main())
