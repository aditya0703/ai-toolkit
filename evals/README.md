# Evals

| Tier | What it answers | Run | Cost |
|---|---|---|---|
| 1. Static | Is every file valid, linked, licensed and in date? | `python3 tools/validate.py` | Free |
| 2. Skills | Does the skill load when it should, stay quiet when it should not, and help? | `claude plugin eval plugins/<pack>` | Paid |
| 3. Prompts | Do the prompts hold up on more than one model? | `cd evals/prompts && npx promptfoo@latest eval` | Paid |
| 4. Team | Do the reviewers catch planted defects? | [planted-defects](swarm/planted-defects/README.md) | Paid |

## Where things are

- `triggers.yaml`: one request that should load each skill and one that should not. `tools/gen_evals.py` turns them into cases in `plugins/<pack>/evals/`.
- `plugins/<pack>/evals/outcome-*`: hand-written cases that check the result.
- `judges/`: prompts that grade one quality each. Not validated yet, see [judges/README.md](judges/README.md).
- `fixtures/`: a sample app and a broken skill for the validator.

## Skill evals

Needs Claude Code 2.1.269 or later and a signed-in account. Copilot has no equivalent that we know of. For Copilot, send the same prompts with `copilot -p` and read the results.

```bash
# One case, one run, to try it out
claude plugin eval plugins/field-engineering --case outcome-pilot-scorecard --runs 1 --ablation none

# A pack, with and without the plugin, with a spending limit
claude plugin eval plugins/field-engineering --tag outcome --max-cost-usd 10 --no-publish
```

Each case runs three times with the plugin and three times without by default. Start with `--tag outcome`. The trigger cases for one pack can add up to well over a hundred runs.

A skill that does not beat the run without it should be fixed or removed. Record results in [docs/eval-report.md](../docs/eval-report.md), including the bad ones.
