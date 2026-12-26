---
name: track-work
description: Use when work spans several tasks, agents or sessions and needs a shared record, or when the user asks what is done, what is blocked or what is next. Keeps one Markdown file per task and generates a status board from them.
license: MIT
compatibility: The script needs Python 3.9 or later and no packages.
metadata:
  source: original
---

# Track work

One file per task in `work/tasks/`. The board is generated, so it cannot drift. Any tool or person can pick up from the files alone.

If the team already uses Jira, Linear or GitHub Issues, keep using it. Use this for agent work inside the repo and put the ticket link in Context.

## Commands

The script is in this skill's folder. Run it from the project root.

```bash
python3 <skill-dir>/scripts/board.py new "Validate skill frontmatter" --owner implementer --reviewer code-reviewer --paths "tools/**"
python3 <skill-dir>/scripts/board.py          # check every task and write work/BOARD.md
python3 <skill-dir>/scripts/board.py --check  # check only, exit 1 on errors. Good for CI.
```

## Task file

`new` fills in the template from `assets/task.md`. Fields:

| Field | Meaning |
|---|---|
| `id` | `T-0001`, matches the file name |
| `status` | `todo`, `in_progress`, `in_review`, `changes_requested`, `blocked`, `done`, `dropped` |
| `owner`, `reviewer` | Different roles. Nobody reviews their own work. |
| `depends_on` | Task IDs that must be `done` first |
| `paths` | Files this task may change. Two active tasks must not overlap. |
| `acceptance` | Checks with an expected result, `AC1` onward |
| `blocked_on` | Required when blocked: the reason and who can clear it |

The body has **Goal** (two sentences), **Context** (links) and **Handoffs** (append only, see the `handoff` skill).

## What the check enforces

- IDs are unique and match file names. Dependencies exist and have no cycles.
- A `done` task has evidence for every acceptance criterion and no unfinished dependency.
- A `blocked` task says what it is blocked on.
- Active tasks do not claim the same paths.

## Rules

- Change `status` when it changes, not at the end of the day.
- Only the orchestrator, or the person leading, sets `done`.
- New work found along the way becomes a new task. Do not grow the current one.
- Commit once per finished task and put the ID in the message: `feat(api): add rate limit [T-0012]`.
