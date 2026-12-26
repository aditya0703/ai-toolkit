#!/usr/bin/env python3
"""Static checks for the whole toolkit. No model calls, no network.

    python3 tools/validate.py            check this repo
    python3 tools/validate.py <folder>   check one skill or agent folder, for example a fixture

Checks: manifests, skill and agent frontmatter, sizes, links, references to skills that do not
exist, licenses and sources, secrets, hidden characters, files hidden by .gitignore, prompts,
judges, eval cases, the task board and every generated file.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

import yaml

from _common import PORTABLE_FIELDS, ROOT, load_yaml, split_frontmatter

NAME = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
TOOLS = {"Agent", "Read", "Grep", "Glob", "Bash", "Edit", "Write", "WebSearch", "WebFetch"}
SECRETS = {
    "GitHub token": r"\bgh[pousr]_[A-Za-z0-9]{36,}\b",
    "AWS access key": r"\bAKIA[0-9A-Z]{16}\b",
    "private key": r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----\s+[A-Za-z0-9+/=]{40,}",
    "Anthropic key": r"\bsk-ant-[A-Za-z0-9-]{24,}\b",
    "Slack token": r"\bxox[abprs]-[A-Za-z0-9-]{20,}\b",
}
EXAMPLE_LINKS = {"plugins/architecture/skills/domain-modeling/GLOSSARY-FORMAT.md"}
SIDE_EFFECT_FIELD = "disable-model-invocation"
errors: list[str] = []
warnings: list[str] = []


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix() if path.is_relative_to(ROOT) else str(path)


def front_of(path: Path) -> tuple[dict, str]:
    try:
        return split_frontmatter(path.read_text(encoding="utf-8"))
    except (ValueError, yaml.YAMLError) as problem:
        errors.append(f"{rel(path)}: {str(problem).splitlines()[0]}")
        return {}, ""


def check_skill(path: Path) -> None:
    front, body = front_of(path)
    if not front:
        return
    where, name = rel(path), str(front.get("name", ""))
    extra = [k for k in front if k not in PORTABLE_FIELDS and k != SIDE_EFFECT_FIELD]
    if extra:
        errors.append(f"{where}: field not portable: {', '.join(extra)}")
    if name != path.parent.name or not NAME.fullmatch(name) or len(name) > 64:
        errors.append(f"{where}: name {name!r} must match the folder and use a-z, 0-9 and hyphens")
    about = str(front.get("description", ""))
    if not 40 <= len(about) <= 1024:
        errors.append(f"{where}: description is {len(about)} characters, must be 40 to 1024")
    if "<" in about or ">" in about:
        errors.append(f"{where}: description contains angle brackets")
    if not re.search(r"\b(use|when|before|after|if)\b", about, re.I):
        errors.append(f"{where}: description does not say when to use it")
    if not front.get("license"):
        errors.append(f"{where}: no license")
    meta = front.get("metadata") or {}
    source = meta.get("source", "")
    if source != "original" and not (source.startswith("https://github.com/") and re.fullmatch(r"[0-9a-f]{40}", str(meta.get("commit", ""))) and meta.get("changes")):
        errors.append(f"{where}: metadata needs source: original, or source, commit and changes")
    lines = body.count("\n")
    if lines > 500:
        errors.append(f"{where}: {lines} lines, the limit is 500")
    elif lines > 200 and source == "original":
        warnings.append(f"{where}: {lines} lines, aim for 200")


def check_agent(path: Path) -> None:
    front, body = front_of(path)
    if not front:
        return
    where = rel(path)
    extra = [k for k in front if k not in ("name", "description", "tools")]
    if extra:
        errors.append(f"{where}: field not portable: {', '.join(extra)}")
    if front.get("name") != path.stem:
        errors.append(f"{where}: name must match the file")
    if len(str(front.get("description", ""))) < 40:
        errors.append(f"{where}: description is missing or too short")
    unknown = {t.strip() for t in str(front.get("tools", "")).split(",")} - TOOLS
    if unknown:
        errors.append(f"{where}: unknown tools: {', '.join(sorted(unknown))}")
    if len(body) > 30000:
        errors.append(f"{where}: body is over 30,000 characters")
    for heading in ("## Requires", "## Steps", "## Do not"):
        if heading not in body:
            errors.append(f"{where}: missing section {heading!r}")
    if path.stem != "orchestrator":
        for heading in ("## Return", "## Hands to"):
            if heading not in body:
                errors.append(f"{where}: missing section {heading!r}")


def check_links(path: Path) -> None:
    if rel(path) in EXAMPLE_LINKS:
        return
    text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)
    for match in re.finditer(r"\]\((?!https?:|#|mailto:|vscode:)([^)\s]+)\)", text):
        target = match[1].split("#")[0]
        if target and not (path.parent / target).exists():
            errors.append(f"{rel(path)}: broken link {match[1]}")


def check_text(path: Path) -> None:
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return
    for label, pattern in SECRETS.items():
        if re.search(pattern, text):
            errors.append(f"{rel(path)}: looks like a {label}")
    hidden = {f"U+{ord(c):04X}" for c in text if unicodedata.category(c) == "Cf" and c not in "\u200d\ufeff"}
    if hidden:
        errors.append(f"{rel(path)}: hidden characters {', '.join(sorted(hidden))}")


def check_manifests() -> None:
    market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    listed = {p["name"]: p for p in market["plugins"]}
    folders = {p.name for p in (ROOT / "plugins").iterdir() if p.is_dir()}
    if set(listed) != folders:
        errors.append(f"marketplace.json and plugins/ differ: {sorted(set(listed) ^ folders)}")
    for name in sorted(folders & set(listed)):
        data = json.loads((ROOT / "plugins" / name / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        for field in ("name", "version", "description"):
            if data.get(field) != listed[name].get(field):
                errors.append(f"plugins/{name}: {field} differs from marketplace.json")


def check_references(skills: dict[str, Path], agents: set[str]) -> None:
    """Names in the routing tables and agent files must exist."""
    known = set(skills) | agents
    places = [*ROOT.glob("plugins/core/agents/*.md"), *ROOT.glob("docs/guides/*.md"),
              ROOT / "research/gap-map.md", ROOT / "plugins/core/skills/toolkit-guide/SKILL.md", ROOT / "plugins/core/skills/orchestrate/SKILL.md"]
    places += [p for p in skills.values() if "source: original" in p.read_text(encoding="utf-8")]
    allowed = {"field-engineering", "ai-engineering", "ai-toolkit", "copilot-cli"}
    for path in places:
        for token in set(re.findall(r"`([a-z]+(?:-[a-z]+)+)`", path.read_text(encoding="utf-8"))):
            if token not in known | allowed:
                errors.append(f"{rel(path)}: `{token}` is not a skill or agent here")


def check_ledger(skills: dict[str, Path]) -> None:
    data = load_yaml(ROOT / "research" / "sources.yaml")
    recorded = {}
    for source in data["sources"]:
        for field in ("repo", "commit", "license", "license_file", "decision", "review", "reason"):
            if not source.get(field):
                errors.append(f"sources.yaml: {source.get('repo')}: missing {field}")
        for asset in source.get("assets", []) + source.get("manual", []):
            recorded[asset["to"]] = source
    for name, path in skills.items():
        key = f"{path.parent.parent.parent.name}/{name}"
        front, _ = front_of(path)
        origin = (front.get("metadata") or {}).get("source")
        if (origin != "original") != (key in recorded):
            errors.append(f"{rel(path)}: source and research/sources.yaml disagree")
        elif key in recorded:
            source = recorded[key]
            if front["metadata"].get("commit") != source["commit"]:
                errors.append(f"{rel(path)}: commit differs from research/sources.yaml")
            if source["license"] != "MIT" and front.get("license") != source["license"]:
                errors.append(f"{rel(path)}: license differs from research/sources.yaml")
            if not (ROOT / "licenses" / (source["repo"].replace("/", "__") + ".txt")).exists():
                errors.append(f"{source['repo']}: license text missing from licenses/")


def check_library(skills: dict[str, Path]) -> None:
    for path in sorted((ROOT / "prompts").glob("*/*.md")):
        if path.parent.name == "system":
            continue
        front, body = front_of(path)
        for field in ("title", "use_when", "inputs"):
            if front and not front.get(field):
                errors.append(f"{rel(path)}: missing {field}")
        used = set(re.findall(r"\{\{([a-z_]+)\}\}", body))
        if front and used != set(front.get("inputs") or []):
            errors.append(f"{rel(path)}: inputs and placeholders differ: {sorted(used ^ set(front.get('inputs') or []))}")
    for path in sorted((ROOT / "evals" / "judges").glob("*.md")):
        if path.name == "README.md":
            continue
        _, body = front_of(path)
        for part in ("PASS", "FAIL", "Result: Pass", "Result: Fail", '"critique"', '"result"'):
            if part not in body:
                errors.append(f"{rel(path)}: judge is missing {part!r}")
    covered = {s for group in load_yaml(ROOT / "evals" / "triggers.yaml").values() for s, v in group.items() if v.get("fires") and v.get("quiet")}
    for name in sorted(set(skills) - covered):
        errors.append(f"evals/triggers.yaml: {name} needs a fires and a quiet prompt")
    for name in sorted(covered - set(skills)):
        errors.append(f"evals/triggers.yaml: {name} is not a skill")
    for path in ROOT.glob("plugins/*/evals/*/case.yaml"):
        data = load_yaml(path)
        if data.get("name") != path.parent.name or not data.get("graders") or not data.get("execution", {}).get("prompt"):
            errors.append(f"{rel(path)}: needs a matching name, a prompt and graders")


def check_generated() -> None:
    for script in ("catalog.py", "gen_evals.py", "board.py"):
        done = subprocess.run([sys.executable, str(ROOT / "tools" / script), "--check"], cwd=ROOT, capture_output=True, text=True)
        if done.returncode:
            errors.append(f"tools/{script} --check: {(done.stdout + done.stderr).strip()}")


def tracked() -> list[Path]:
    done = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT, capture_output=True, text=True)
    if done.returncode == 0:
        return [p for p in (ROOT / f for f in done.stdout.splitlines()) if p.is_file()]
    return [p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts]


def check_ignored() -> None:
    """A source file that .gitignore hides would never reach anyone who clones the repo."""
    done = subprocess.run(["git", "ls-files", "-oi", "--exclude-standard", "plugins", "prompts", "evals", "tools", "docs", "research", "work", "licenses"],
                          cwd=ROOT, capture_output=True, text=True)
    for name in done.stdout.splitlines():
        if "__pycache__" not in name and "/evals/results/" not in name:
            errors.append(f"{name}: hidden by .gitignore, so it would not be committed")


def main(argv: list[str]) -> int:
    if argv:
        folder = Path(argv[0]).resolve()
        found = sorted(folder.rglob("SKILL.md"))
        for path in found:
            check_skill(path)
        others = [p for p in sorted(folder.glob("*.md")) if p not in found]
        for path in others:
            check_agent(path)
        if not found and not others:
            errors.append(f"{folder}: nothing to check")
        count = f"{len(found)} skills, {len(others)} agents"
    else:
        skills: dict[str, Path] = {}
        for path in sorted(ROOT.glob("plugins/*/skills/*/SKILL.md")):
            check_skill(path)
            if path.parent.name in skills:
                errors.append(f"{rel(path)}: skill name is already used in another pack")
            skills[path.parent.name] = path
        agents = sorted(ROOT.glob("plugins/*/agents/*.md"))
        for path in agents:
            check_agent(path)
        for path in tracked():
            if path.suffix == ".md":
                check_links(path)
            check_text(path)
        check_ignored()
        check_manifests()
        check_references(skills, {p.stem for p in agents})
        check_ledger(skills)
        check_library(skills)
        check_generated()
        count = f"{len(skills)} skills, {len(agents)} agents"
    for line in warnings:
        print("warning:", line)
    for line in errors:
        print("error:", line)
    print(f"{count}, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
