---
id: T-0001
title: Orient repository
phase: 0
status: done
owner: orchestrator
reviewer: code-reviewer
depends_on: []
paths: [docs/blueprint.md, work/BOARD.md, work/tasks/T-0001-orient.md]
acceptance:
  - {id: AC1, check: "Repository state and tool inventory are recorded", expect: "exit 0"}
  - {id: AC2, check: "License, visibility, tools and priority user are recorded", expect: "exit 0"}
updated: 2026-12-26
---

## Goal

Establish repository state and record the Phase 0 decisions.

## Context

- [Blueprint](../../docs/blueprint.md)
- [Board](../BOARD.md)

## Handoffs

- from: orchestrator
  to: orchestrator
  summary: Checked Git state, ignore rules, local tools and first-run artifacts.
  changed: [docs/blueprint.md, work/BOARD.md, work/tasks/T-0001-orient.md, .gitignore]
  decisions:
    - "MIT, public, both tools and Forward deployed engineer are the default Phase 0 choices."
  evidence:
    - {ac: AC1, ran: "git status --short --branch", result: "main tracking origin/main; README.md modified; prompts/ untracked"}
    - {ac: AC2, ran: "User selection", result: "MIT; public; both; Forward deployed engineer"}
  open: none
  next: Begin source research for the gap map.
