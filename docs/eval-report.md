# Eval report

## Status on 2026-12-26: static checks only

No eval in this repo has been run against a model yet. Running them needs a signed-in Claude Code account and costs money, so it waits for a yes from the owner.

| Check | Result |
|---|---|
| Static validation of every file | Passed |
| Tests for the scripts in `tools/` | Passed |
| All 7 packs install in Claude Code 2.1.358 | Passed |
| All 7 packs install in Copilot CLI 1.0.129 | Passed |
| Planted defects are real, and the change's own tests miss them | Passed |
| Skills load for the right requests | Not run |
| Skills beat the same request without them | Not run |
| Reviewers catch both planted defects | Not run |
| Judges agree with human labels | Not run |
| Behavior in Copilot in VS Code | Not run |

## Run first

```bash
claude plugin eval plugins/field-engineering --tag outcome --max-cost-usd 10 --no-publish
```

Three cases, six runs each. Add the results below.

## Results

| Date | Pack | Cases | With | Without | Difference | Model | Cost | Notes |
|---|---|---|---|---|---|---|---|---|
