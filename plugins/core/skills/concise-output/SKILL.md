---
name: concise-output
description: Use when writing status updates, summaries, reports or replies during engineering work, or when the user says responses are too long, asks for a TL;DR, or wants less narration. Sets the result-first format and cuts filler without losing facts.
license: MIT
metadata:
  source: original
---

# Concise output

The reader wants to know what happened and what they need to do. Put that first and stop when it is said.

## Rules

1. **Result first.** The first line answers the question or states the outcome.
2. **No preamble, no recap.** Skip restating the request, announcing the next step and summarizing what you just said.
3. **Default to 8 lines or fewer.** Go longer only when the reader needs the detail to act.
4. **Facts over adjectives.** "14 tests pass, 1 skipped" beats "comprehensive test coverage".
5. **Link detail, do not paste it.** Name the file and line.
6. **One list level.** If you need nested bullets, write a table or a file.
7. **Bad news goes at the top**, in plain words.

## Status format

```
<phase or task> | <done>/<total> | <blocked count> blocked
Done: <what finished, with evidence>
Next: <one thing>
Need from you: <a decision or access> | nothing
```

## Never cut

- A failed check, a skipped step or anything you could not verify
- Security, data loss, cost or legal warnings
- The exact command, path, version or number the reader must use
- An assumption you made on the reader's behalf

## Example

Before:

> I've gone ahead and taken a look at the failing tests. After investigating, I found that there were some issues with the date handling. I've made some changes that should hopefully resolve the problem. Let me know if you'd like me to continue!

After:

> Fixed: `parseDate` treated UTC as local time (`src/dates.ts:41`). All 212 tests pass, including a new one for DST. Not checked: the import job, which needs staging access.

For prose other people will read, such as a README or a customer email, use `humanizer` after this.
