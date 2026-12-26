---
id: T-0008
title: Check the packs in Copilot in VS Code
phase: 6
status: done
owner: test-engineer
reviewer: orchestrator
depends_on: [T-0005]
paths: []
acceptance:
  - {id: AC1, check: "Load core and field-engineering through Copilot CLI with --plugin-dir", expect: "both packs are enabled"}
  - {id: AC2, check: "Load all packs through both CLIs and verify inventories", expect: "7 of 7 packs in Claude and 7 of 7 in Copilot"}
updated: 2026-12-26
---

## Goal

Confirm it works in the tool the owner uses every day.

## Context

- [Install steps](../../README.md)

## Handoffs

- from: test-engineer
  to: orchestrator
  summary: Both CLIs loaded the seven local packs and exposed their plugin inventories.
  changed: []
  decisions: ["This verification used local plugin loading only; no model call or paid eval was made."]
  evidence:
    - {ac: AC1, ran: "Copilot plugin list with --plugin-dir for all seven packs", result: "core, field-engineering, developer, architecture, principal, ai-engineering and platform enabled"}
    - {ac: AC2, ran: "Claude plugin install and plugin list for ai-toolkit", result: "all seven packs installed and enabled"}
  open: none
  next: Run a real customer-pilot prompt only if the owner wants model use outside this no-paid setup.
