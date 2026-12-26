---
name: rollback
description: Use before any risky release to write and test the way back, or during an incident when deciding whether to roll back, roll forward or switch something off. Covers code, config, data, infrastructure and AI model or prompt changes.
license: MIT
metadata:
  source: original
---

# Rollback

Write the way back before you go. During an incident, restore service first and explain later.

## In an incident now

1. What changed last? Deploys, flags, config, data jobs, certificates, dependencies, model or prompt versions.
2. Pick the fastest safe action:

| Situation | Do |
|---|---|
| There is a flag | Turn it off |
| Bad deploy, no data change | Redeploy the last good version |
| Bad config or prompt | Restore the previous version |
| New code wrote data the old code cannot read | Do not roll back code blindly. Stop the writes, then roll forward. |
| Cause unknown, damage growing | Stop the damaging path: disable the job, block the route, go read-only |

3. Say what you are about to do and who approved it. Then do one thing at a time.
4. Confirm with the user-facing signal, not with the deploy tool.
5. Save logs and the bad version before they disappear.

Production changes need an explicit yes from the person in charge.

## Before a release

Copy [the plan](assets/rollback-plan.md) and answer:

- **Trigger.** Which number, for how long, means go back? Decide now. In the moment everyone wants five more minutes.
- **Who** can do it without asking anyone?
- **How.** Exact commands, and how long it takes.
- **Point of no return.** After which step does the old version stop working?
- **What does not come back.** Sent emails, payments, deleted rows, events others already consumed.

## Make it possible

- **Database:** add first, use later, remove last. Old and new code must both work with every schema in between. Use `deprecation-and-migration`.
- **Artifacts:** keep the last good build deployable without rebuilding.
- **Config, prompts and models:** version them and release them like code.
- **Flags:** default to off, and remove them when done.
- **Queues and caches:** old code will meet new messages and entries. Version them.
- **AI behavior:** keep the previous model and prompt version callable until the new one has proved itself.

## Test it

Do it in staging with production-like data, and time it. A rollback nobody has run is a hope. For high-risk systems, practice in production at a quiet hour.

## Afterwards

Write down what triggered it, how long detection and recovery took, and what would have made it a one-minute job. Use `incident-postmortem`.
