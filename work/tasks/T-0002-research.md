---
id: T-0002
title: Research existing assets
phase: 1
status: done
owner: researcher
reviewer: orchestrator
depends_on: [T-0001]
paths: [research/sources.yaml, research/gap-map.md]
acceptance:
  - {id: AC1, check: "Candidate sources record commit, license and decision", expect: "Every source has required evidence"}
  - {id: AC2, check: "Every Mission job maps to adopt, adapt, write or link", expect: "One complete gap-map entry per job"}
updated: 2026-12-26
---

## Goal

Research and classify reusable assets for the four user groups and listed pack areas.

## Context

- [Builder prompt](../../prompts/system/toolkit-builder.md)
- [Phase 0 blueprint](../../docs/blueprint.md)

## Handoffs

- from: researcher
  to: orchestrator
  summary: Cloned and reviewed 20 repositories. 12 are reused in part and 8 are linked.
  changed: [research/sources.yaml, research/gap-map.md, research/links.yaml]
  decisions:
    - "trailofbits/skills is linked, because its share-alike license does not fit an MIT repo."
    - "mattpocock pr was rejected. Its credits say it is a near copy of a third repo."
    - "awesome-copilot conventional-commit was rejected. It tells the agent to commit without confirmation."
    - "FDEOps is linked, because most of its skills need its own command. demo-prep was adapted."
  evidence:
    - {ac: AC1, ran: "python3 tools/validate.py", result: "ledger check passes: repo, commit, license file, decision, review depth and reason for every source"}
    - {ac: AC2, ran: "read research/gap-map.md", result: "every job in the Mission table has a decision and an asset"}
  open: ["Some large upstream skills were reviewed by outline, not word for word. The ledger marks which."]
  next: Finish the blueprint.
