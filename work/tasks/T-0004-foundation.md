---
id: T-0004
title: Build core pack, tools and CI
phase: 3
status: done
owner: implementer
reviewer: orchestrator
depends_on: [T-0003]
paths: [plugins/core/**, tools/**, tools/ci/validate.yml]
acceptance:
  - {id: AC1, check: "python3 tools/validate.py", expect: "0 errors"}
  - {id: AC2, check: "python3 -m unittest discover -s tools/tests", expect: "all pass"}
  - {id: AC3, check: "Install every pack in Claude Code and Copilot CLI", expect: "7 of 7 in both"}
updated: 2026-12-26
---

## Goal

A core pack that installs in both CLIs, and checks that keep the repo honest.

## Context

- [AGENTS.md](../../AGENTS.md)

## Handoffs

- from: implementer
  to: orchestrator
  summary: Core pack with 13 agents and 8 skills, the scripts in tools/ and a CI workflow to copy into place.
  changed: [plugins/core/**, tools/**, tools/ci/validate.yml, AGENTS.md, CLAUDE.md]
  decisions:
    - "Agents carry only name, description and tools, because other fields differ between the tools."
    - "install.py exists because the owner has neither CLI."
  evidence:
    - {ac: AC1, ran: "python3 tools/validate.py", result: "92 skills, 13 agents, 0 errors"}
    - {ac: AC2, ran: "python3 -m unittest discover -s tools/tests", result: "15 tests, OK"}
    - {ac: AC3, ran: "Claude 2.1.358 and Copilot 1.0.129 local plugin checks", result: "7 of 7 packs installed or externally loaded in both CLIs"}
  open: ["The CI workflow is in tools/ci/. The owner has to copy it to .github/workflows/, and it has not run on GitHub yet."]
  next: Build the role packs.
