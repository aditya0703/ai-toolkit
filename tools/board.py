#!/usr/bin/env python3
"""Shortcut to the task board script inside the track-work skill."""
import runpy
import sys
from pathlib import Path

script = Path(__file__).resolve().parent.parent / "plugins" / "core" / "skills" / "track-work" / "scripts" / "board.py"
sys.argv[0] = str(script)
runpy.run_path(str(script), run_name="__main__")
