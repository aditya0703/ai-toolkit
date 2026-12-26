# Evals

Every check in this repository is local and uses no model API. Nothing here needs a paid service, provider key, or usage budget.

| Check | What it answers | Run |
|---|---|---|
| Static validation | Are files, licenses, references, task records and generated files consistent? | `python3 tools/validate.py` |
| Tool tests | Do the installer, board and parser behave as expected? | `python3 -m unittest discover -s tools/tests` |
| Planted-defect proof | Do the fixture's own tests miss the two seeded bugs, and do hidden tests catch them? | `python3 evals/swarm/planted-defects/score.py --prove` |

These checks validate repository structure and fixture behavior. They do not measure whether an AI model follows a skill or catches a defect. Model behavior remains unmeasured; this toolkit does not include or run model-call evals.

## Where things are

- `triggers.yaml`: one request that should load each skill and one that should not. `tools/gen_evals.py` turns them into review fixtures in `plugins/<pack>/evals/`; it does not run them.
- `plugins/<pack>/evals/outcome-*`: hand-written cases that check the result.
- `judges/`: human-readable grading rubrics for future offline/manual review. They have not been calibrated against model outputs.
- `fixtures/`: a sample app and a broken skill for the validator.
