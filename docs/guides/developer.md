# Guide: developer

Install `core` and `developer`.

| You want to | Say something like | Skill |
|---|---|---|
| Learn a new codebase | "I inherited this repo and there are no docs. Map it." | `acquire-codebase-knowledge` |
| Turn an idea into a spec | "I want team workspaces but it's just an idea." | `spec-driven-development` |
| Plan it | "The spec is approved. Lay out the steps." | `writing-plans` |
| Build it | "Take the next item from the plan." | `incremental-implementation`, `test-driven-development` |
| Find a bug | "Checkout fails for 1 in 50 users since yesterday." | `systematic-debugging` |
| Clean up | "Five nested ifs, nobody wants to touch it." | `code-simplification` |
| Make it fast | "The orders page takes nine seconds." | `performance-optimization` |
| Check security | "This endpoint takes a filename from the URL." | `security-and-hardening` |
| Get a review | "Look over this diff before I merge." | `code-review-and-quality` |
| Answer a review | "Two of these six comments seem wrong." | `receiving-code-review` |
| Open the PR | "My branch is ready." | `pr-description` |
| Upgrade | "We're two majors behind and there's an advisory." | `dependency-upgrade` |

**A whole feature:** pick the `orchestrator` agent and describe the goal. It runs spec, design, build, review and docs, and tracks tasks in `work/`.

**A small fix:** skip the team. Build it, then ask `code-reviewer` in a new chat. A fresh context catches what the first one missed.
