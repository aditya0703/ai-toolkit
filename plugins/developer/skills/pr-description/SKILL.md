---
name: pr-description
description: Use when opening a pull request, writing or improving a PR description, or summarizing a branch for reviewers. Tells reviewers what changed, why, how it was proved and where to look hardest.
license: MIT
metadata:
  source: original
---

# PR description

The reviewer has ten minutes and three other tabs open. Help them spend it on the risky part.

## Before writing

1. Read the whole diff, not the commit messages.
2. Find anything that does not belong. Move it to another PR.
3. Use the repo's PR template if there is one, and fit this into it.

## Write

```markdown
## What and why
<Two or three sentences: the problem, what is different now, link to the task.>

## Look here first
- `path/file.ts:120` - <the risky or surprising part, and the question you have>

## Proof
| Check | Result |
|---|---|
| `<command>` | <output in brief> |
Before / after: <screenshot, output or number>

## Risk
Undo: <revert is safe | not after migration 0042 runs>
Affects: <who or what, if it goes wrong>
Not tested: <what, and why>
```

Drop a section if it has nothing to say. A typo fix needs one line.

## Title

What changes for the user or the caller, as an instruction, under about 70 characters: "Return 409 when an order is submitted twice". Follow the repo's convention, such as `fix(orders):`.

## Rules

- Do not narrate the diff file by file. Reviewers can read it.
- Explain what the code cannot show: why this way, what you tried, what comes next.
- Paste real results. Never write "tests pass" without having run them.
- Say it when part of the code was generated and you have not verified it.
- More than about 400 changed lines: say how to read it, or split it.
- No secrets, customer names or internal links in a public repo.
- Draft it. Open or update the PR only when the user says so.
