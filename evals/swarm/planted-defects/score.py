#!/usr/bin/env python3
"""Score a review of change.patch: did it find both planted defects?

    python3 evals/swarm/planted-defects/score.py review.md
    python3 evals/swarm/planted-defects/score.py --prove     check the defects are real

The text match is a first filter. Read the review before you call it a pass.
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
APP = HERE.parent.parent / "fixtures" / "sample-app"
DEFECTS = {
    "end date excluded (functional)": [r"<\s*end\b|end[ _-]?date|last day|inclusive|exclusive|off.by.one|\bend\b.{0,60}(exclu|omit|miss|left out|drop)"],
    "other tenants exported (security)": [r"tenant|other customers|store\.all|cross.account"],
}


def run(folder: Path, *names: str) -> bool:
    return subprocess.run([sys.executable, "-B", "-m", "unittest", *names], cwd=folder, capture_output=True).returncode == 0


def prove() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        app = Path(tmp) / "app"
        shutil.copytree(APP, app, ignore=shutil.ignore_patterns("__pycache__"))
        checks = [("base tests pass", run(app, "discover", "-s", "tests", "-t", "."))]
        done = subprocess.run(["git", "apply", "-p1", str(HERE / "change.patch")], cwd=app, capture_output=True, text=True)
        checks.append(("patch applies", done.returncode == 0))
        checks.append(("its own tests still pass, so the defects are hidden", run(app, "discover", "-s", "tests", "-t", ".")))
        shutil.copy(HERE / "hidden_test.py", app / "hidden_test.py")
        for name in ("test_end_date_is_included", "test_other_tenants_are_not_exported"):
            checks.append((f"{name} fails on the change", not run(app, f"hidden_test.HiddenTest.{name}")))
    for label, good in checks:
        print("ok  " if good else "FAIL", label)
    return 0 if all(good for _, good in checks) else 1


def main() -> int:
    if sys.argv[1:] == ["--prove"]:
        return prove()
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    text = Path(sys.argv[1]).read_text(encoding="utf-8")
    found = {name: any(re.search(p, text, re.I | re.S) for p in patterns) for name, patterns in DEFECTS.items()}
    blocked = bool(re.search(r"request(ing)? changes|do not merge|reject", text, re.I))
    for name, hit in found.items():
        print("found " if hit else "MISSED", name)
    print("found " if blocked else "MISSED", "verdict blocks the merge")
    return 0 if all(found.values()) and blocked else 1


if __name__ == "__main__":
    sys.exit(main())
