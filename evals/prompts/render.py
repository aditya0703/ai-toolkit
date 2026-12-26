"""Load a prompt from prompts/ and fill in its placeholders, so evals test the real files."""
from pathlib import Path

LIBRARY = Path(__file__).resolve().parents[2] / "prompts"


def fill(name: str, variables: dict) -> str:
    text = next(LIBRARY.glob(f"*/{name}.md")).read_text(encoding="utf-8")
    body = text.split("\n---\n", 1)[1].strip()
    for key, value in variables.items():
        body = body.replace("{{" + key + "}}", str(value))
    return body


def customer_update(context: dict) -> str:
    return fill("customer-update", context["vars"])


def turn_notes_into_actions(context: dict) -> str:
    return fill("turn-notes-into-actions", context["vars"])


def security_review(context: dict) -> str:
    return fill("security-review", context["vars"])


def make_it_shorter(context: dict) -> str:
    return fill("make-it-shorter", context["vars"])
