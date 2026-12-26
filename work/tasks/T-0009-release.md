---
id: T-0009
title: Release v0.1.0
phase: 7
status: todo
owner: platform-engineer
reviewer: orchestrator
depends_on: [T-0006, T-0007, T-0008]
paths: [CHANGELOG.md, README.md]
acceptance:
  - {id: AC1, check: "Fresh clone, follow the README", expect: "works in under five minutes"}
  - {id: AC2, check: "Owner approves the push and the tag", expect: "a clear yes"}
updated: 2026-12-26
---

## Goal

Other people can install it from GitHub.

## Context

- [Changelog](../../CHANGELOG.md)

## Handoffs

None yet.
