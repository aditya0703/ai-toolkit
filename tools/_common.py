"""Helpers shared by the toolkit scripts."""
from __future__ import annotations

import json
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is missing. Run: python3 -m pip install -r tools/requirements.txt")

ROOT = Path(__file__).resolve().parent.parent
PORTABLE_FIELDS = ("name", "description", "license", "compatibility", "metadata", "allowed-tools")


def load_yaml(path: Path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def split_frontmatter(text: str) -> tuple[dict, str]:
    """Return (frontmatter, body). Raises ValueError when there is no valid block."""
    if not text.startswith("---\n"):
        raise ValueError("no frontmatter")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError("frontmatter is not closed")
    front = yaml.safe_load(text[4:end])
    if not isinstance(front, dict):
        raise ValueError("frontmatter is not a mapping")
    body = text[end + 4 :]
    return front, body[1:] if body.startswith("\n") else body


def dump_frontmatter(front: dict) -> str:
    """Write frontmatter in a fixed order, one line per field, strings quoted only when needed."""
    lines = ["---"]
    for key in PORTABLE_FIELDS:
        if key not in front:
            continue
        value = front[key]
        if isinstance(value, dict):
            lines.append(f"{key}:")
            lines += [f"  {k}: {scalar(v)}" for k, v in value.items()]
        else:
            lines.append(f"{key}: {scalar(value)}")
    return "\n".join(lines) + "\n---\n"


def scalar(value) -> str:
    text = str(value)
    try:
        plain = yaml.safe_load(f"k: {text}") == {"k": text}
    except yaml.YAMLError:
        plain = False
    return text if plain and "\n" not in text else json.dumps(text, ensure_ascii=False)
