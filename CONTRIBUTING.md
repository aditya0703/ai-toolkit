# Contributing

## Add a skill

1. Check [the catalog](docs/catalog.md). Improving a skill beats adding a similar one.
2. Look for an open-source skill to reuse. Record what you find in `research/sources.yaml`, including what you rejected.
3. **Reusing:** add it under `assets` with its commit and run `python3 tools/import_upstream.py`. **Writing:** create `plugins/<pack>/skills/<name>/SKILL.md` with `license: MIT` and `metadata.source: original`.
4. Add a `fires` and a `quiet` line to `evals/triggers.yaml`. Use words a user would type.
5. Run:

```bash
python3 tools/gen_evals.py && python3 tools/catalog.py && python3 tools/validate.py
```

6. Open a pull request that says which job it helps with, and show one real example of it in use.

## Turn on CI

The checks run on every pull request once this file is in place:

```bash
mkdir -p .github/workflows && cp tools/ci/validate.yml .github/workflows/
```

## Licenses

Copy MIT, Apache-2.0, or CC-BY-4.0 work with the folder-specific notice and attribution retained. Check the folder as well as the repo, because some folders have their own license. Link CC-BY-SA unless the share-alike obligations can be preserved, and link unlicensed work in `research/links.yaml`.

## What gets rejected

- Instructions to skip confirmation, tests or security checks
- Scripts that nobody read, or that download and run code
- Skills that tell the model what it already knows
- Customer names, data or secrets
