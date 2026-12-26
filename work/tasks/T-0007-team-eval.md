---
id: T-0007
title: Run the planted-defect test on the reviewers
phase: 4
status: todo
owner: eval-engineer
reviewer: orchestrator
depends_on: [T-0004]
paths: [evals/swarm/**]
acceptance:
  - {id: AC1, check: "score.py on three separate review runs", expect: "both defects found and changes requested, 3 of 3"}
updated: 2026-12-26
---

## Goal

Prove that the review agents catch what the tests miss. The builder prompt puts this before the packs. It is still open, because it needs a signed-in session.

## Context

- [Steps](../../evals/swarm/planted-defects/README.md)

## Handoffs

None yet.
