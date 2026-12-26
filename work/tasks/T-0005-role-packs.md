---
id: T-0005
title: Build the six role packs
phase: 5
status: done
owner: implementer
reviewer: orchestrator
depends_on: [T-0004]
paths: [plugins/field-engineering/**, plugins/developer/**, plugins/architecture/**, plugins/principal/**, plugins/ai-engineering/**, plugins/platform/**, prompts/**]
acceptance:
  - {id: AC1, check: "Every job in research/gap-map.md has an asset", expect: "no empty row"}
  - {id: AC2, check: "python3 tools/import_upstream.py --check", expect: "0 problems"}
updated: 2026-12-26
---

## Goal

Every job in the gap map has a working path.

## Context

- [Gap map](../../research/gap-map.md)
- [Catalog](../../docs/catalog.md)

## Handoffs

- from: implementer
  to: orchestrator
  summary: Six role packs with 84 skills, 25 prompts, 6 judges and 196 eval cases.
  changed: [plugins/**, prompts/**, evals/**, licenses/**, THIRD_PARTY_NOTICES.md]
  decisions:
    - "Reused text was edited only through research/sources.yaml, so an update can be repeated."
    - "Originals were written where candidates were tutorials, tied to one tool, or missing."
  evidence:
    - {ac: AC1, ran: "read research/gap-map.md", result: "31 rows, each with an asset that exists"}
    - {ac: AC2, ran: "python3 tools/import_upstream.py --check", result: "63 skills from 11 sources, 0 problems"}
  open: ["Quality is unproven until the evals run, see T-0006."]
  next: Run the evals.
