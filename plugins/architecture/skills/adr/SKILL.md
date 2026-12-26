---
name: adr
description: Use when a technical decision that is hard to undo has been made or is about to be, when the user asks for an ADR or decision record, or when someone asks why the system is built this way. Writes a short record in the Nygard format and keeps the log consistent.
license: MIT
metadata:
  source: original
---

# Architecture decision record

One decision, one page, written while people still remember the argument.

## When

Write one only if all three are true:

1. It is expensive to change later.
2. A future reader would ask why.
3. There was a real alternative.

Otherwise put the reason in the pull request.

## Steps

1. Look for `docs/adr/`, `docs/decisions/` or `adr/` and follow the format that is there.
2. If there is none, use `docs/adr/NNNN-short-title.md` and [the template](assets/template.md). Number from the highest existing record.
3. Name the decision, not the topic: "Use Postgres for the job queue", not "Queue options".
4. Write the context as forces that pull in different directions. If nothing conflicts, there was no decision.
5. Write the consequences you accepted, including the bad ones. A record with only benefits will not be trusted.
6. Add the alternatives, one line each on why they lost.
7. Add the trigger for revisiting it: a number, a date or an event.

## Rules

- Status is `proposed`, `accepted`, `rejected` or `superseded by NNNN`.
- Never rewrite an accepted record. Write a new one and link both ways.
- State facts with a source. "Faster" needs a measurement or the word "expected".
- Never mark a decision `accepted` yourself. The person who owns it does that.
