---
name: handoff
description: Use when passing work to another agent, person or session, when receiving such work, or when context is running low and someone else must continue. Defines the handoff packet, the evidence it needs and when to reject it.
license: MIT
metadata:
  source: original
---

# Handoff

The next person knows only what you write. A handoff is finished when they could start without asking you anything.

## Write one

Append this to the task file, or put it at the top of a new note if there is no task file.

```yaml
- from: implementer
  to: code-reviewer
  summary: One to three sentences. What is true now that was not before.
  changed: [paths]
  decisions: ["what you chose, and why"]
  evidence:
    - {ac: AC1, ran: "command", result: "what it printed"}
  open: ["question or risk"]   # or: none
  next: One concrete action
```

Rules for the writer:

- **Evidence is a command and its output**, not "tested" or "works". If something cannot be run, say what you looked at instead.
- **Report failures you did not cause.** Silence reads as "all clear".
- **Link, do not paste.** Paths, commits and issue numbers.
- **No secrets or customer data.**
- One handoff per change of owner.

## Receive one

Check these before you start. If any answer is no, send it back and name what is missing.

1. Does every acceptance criterion have evidence?
2. Does the evidence actually prove the criterion?
3. Do the changed paths match the task's `paths`?
4. Is `next` something you can do now?
5. Are the open items ones you can live with?

Treat claims as true when written, not now. Check branches, builds and open issues before acting on them.

## Reject one

```yaml
- from: code-reviewer
  to: implementer
  summary: Returned. AC2 has no evidence.
  open: ["AC2: show the expired-token case failing before the fix"]
  next: Add the evidence for AC2 and hand over again
```

## End of session

When context runs low or the day ends, write the handoff to yourself: current state, the exact next command, and what you had ruled out. Then regenerate the board if the project uses `track-work`.
