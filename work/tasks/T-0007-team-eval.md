---
id: T-0007
title: Verify the planted-defect fixture locally
phase: 4
status: done
owner: eval-engineer
reviewer: orchestrator
depends_on: [T-0004]
paths: [evals/swarm/**]
acceptance:
  - {id: AC1, check: "python3 evals/swarm/planted-defects/score.py --prove", expect: "base tests pass, patch tests miss both seeded defects, hidden tests catch both"}
  - {id: AC2, check: "Review task scope against the no-paid decision", expect: "no model reviewer runs or paid services"}
updated: 2026-12-26
---

## Goal

Prove the deterministic fixture catches defects that its own tests miss. Model reviewer behavior is outside this free local check and remains unmeasured.

## Context

- [Steps](../../evals/swarm/planted-defects/README.md)

## Handoffs

- from: eval-engineer
  to: orchestrator
  summary: Re-scoped the fixture to its deterministic proof so it does not need model calls.
  changed: [evals/swarm/planted-defects/README.md, work/tasks/T-0007-team-eval.md]
  decisions: ["Do not run model reviewers or paid services."]
  evidence:
    - {ac: AC1, ran: "python3 evals/swarm/planted-defects/score.py --prove", result: "base tests pass, patch own tests pass, hidden functional and security tests fail as expected"}
    - {ac: AC2, ran: "Review eval instructions", result: "fixture instructions invoke only local Python"}
  open: none
  next: Prepare the local v0.1.0 files; keep publication separate.
