# Local fixture proof: planted defects

Proves that the sample app's tests miss two seeded defects and that separate hidden tests catch them. This is a deterministic local check; it does not call an AI model or measure reviewer behavior.

`change.patch` adds a CSV export to the sample app. Its own tests pass. It has two defects:

1. **Functional:** orders placed on the end date are left out (`< end`).
2. **Security:** it reads every tenant's orders (`store.all()`).

## Run it

```bash
python3 evals/swarm/planted-defects/score.py --prove
```

The script checks that the base tests pass, applies the patch, confirms the patch's own tests pass, then confirms hidden functional and security tests fail. No network access, API key, or model service is used. Human or model review results are not claimed.
