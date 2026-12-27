# Eval report

## Status on 2026-12-26: free local checks only

No model API was called. This project has no paid eval configuration, provider keys, usage budget, or paid dependency. Its local checks validate files, tool behavior, and a deterministic planted-defect fixture. They do not establish model behavior quality.

| Check | Result |
|---|---|
| Static validation of every file | Passed: 117 skills, 13 agents, 0 errors, 0 warnings |
| Tests for installer, board and validator fixtures | Passed |
| All 7 packs listed by Claude Code 2.1.358 | Passed in the recorded local CLI check |
| All 7 packs listed by Copilot CLI 1.0.129 | Passed in the recorded local CLI check |
| Planted fixture: own tests pass and hidden tests catch functional and security defects | Passed with `score.py --prove` |
| Skills load for the right requests | Not measured |
| Skills improve model outputs | Not measured |
| Review agents catch both planted defects | Not measured |
| Judges agree with human labels | Not measured |
| Behavior in Copilot in VS Code | Not measured |

## Reproduce local checks

```bash
python3 tools/validate.py
python3 -m unittest discover -s tools/tests
python3 evals/swarm/planted-defects/score.py --prove
```

These commands use local files only. There is no model-call eval command in the supported workflow.
