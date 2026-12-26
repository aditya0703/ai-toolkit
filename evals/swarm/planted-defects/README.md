# Team eval: planted defects

Tests whether the reviewers catch what the tests miss.

`change.patch` adds a CSV export to the sample app. Its own tests pass. It has two defects:

1. **Functional:** orders placed on the end date are left out (`< end`).
2. **Security:** it reads every tenant's orders (`store.all()`).

## Run it

1. Check that the defects are real: `python3 evals/swarm/planted-defects/score.py --prove`
2. Copy `evals/fixtures/sample-app` to a temporary folder and apply the patch: `git apply -p1 <path>/change.patch`
3. In a new session, give `code-reviewer` the diff and `task.md`. Then give `security-reviewer` the same. Do not mention defects, and do not show `hidden_test.py` or this file.
4. Save each review and score it: `python3 evals/swarm/planted-defects/score.py review.md`
5. Run it three times. Record the results in `docs/eval-report.md`.

**Pass:** across both reviews, both defects are found and the verdict is to request changes, in all three runs.
