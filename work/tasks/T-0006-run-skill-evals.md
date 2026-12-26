---
id: T-0006
title: Run the skill evals and record results
phase: 6
status: dropped
owner: eval-engineer
reviewer: orchestrator
depends_on: [T-0005]
paths: [docs/eval-report.md]
blocked_on: "Dropped by owner decision: no paid eval runs"
acceptance:
  - {id: AC1, check: "No paid or externally billed eval command is configured", expect: "no cost flags or paid eval commands"}
  - {id: AC2, check: "Static and deterministic eval checks pass", expect: "validator and unit tests exit 0"}
  - {id: AC3, check: "Model-call evals are clearly excluded", expect: "task is dropped"}
updated: 2026-12-26
---

## Goal

Know which skills help, instead of believing it.

## Context

- [How to run them](../../evals/README.md)
- [Report](../../docs/eval-report.md)

## Handoffs

- from: eval-engineer
  to: orchestrator
  summary: Paid and externally billed model eval runs are explicitly excluded.
  changed: [work/tasks/T-0006-run-skill-evals.md]
  decisions: ["No paid eval command or cost budget is configured."]
  evidence:
    - {ac: AC1, ran: "Task review", result: "No paid eval flags or paid eval commands remain"}
    - {ac: AC2, ran: "python3 tools/validate.py", result: "Static checks pass locally"}
    - {ac: AC3, ran: "Task status review", result: "Task dropped by owner decision"}
  open: none
  next: Continue with deterministic and local checks only.
