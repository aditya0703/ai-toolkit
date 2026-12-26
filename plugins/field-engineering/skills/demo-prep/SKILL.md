---
name: demo-prep
description: Use when a customer demo, show-and-tell or executive walkthrough is coming up. Builds the story around one outcome, decides what runs live, and prepares the hard questions and the fallback.
license: MIT
metadata:
  source: https://github.com/suboss87/fdeops
  path: skills/demo-prep
  commit: 891ee315777bec493ff195bd823c4ca606883c3e
  changes: Rewritten to work without the fde command and its record files. Timing and rehearsal checklist added.
---

# Demo prep

The room buys an outcome. It does not buy effort, and it does not buy architecture.

## You need

- Who will be there, what each person decides and what each one worries about
- What actually works today, with evidence
- What must never appear on screen: real customer data, rates, keys, other customers' names

Never invent a result. If something is a mock, call it a mock.

## Steps

1. **Pick one outcome** the room cares about. Not the part that was hardest to build.
2. **Build five beats, ten minutes.** Their problem in their words. How it works today, including the workaround they will recognize. The new way, live. The one number. What happens next.
3. **Find the one number.** "31 spreadsheet rows to zero." If you have no number, get one before the demo. Do not talk around the gap.
4. **Decide live or recorded for each beat.** Live only if it ran clean twice today, on the same network and account. Everything else is a recording or a screenshot, and you say so.
5. **Write the five hardest questions** and one-line answers with evidence. Include the one you hope nobody asks.
6. **Write the failure line.** The recording to switch to and the sentence that keeps the room: "Let me show you this morning's run while that resets."
7. **Check every screen** for real data, open tabs, notifications and bookmarks.
8. **Rehearse once, timed,** with someone who will interrupt.

## Output

```
Outcome:
The number, and where it comes from:
| Beat | Minutes | Say | Show | Live or recorded | Fallback |
|---|---|---|---|---|---|
Hard questions: 5, with answers
Ask at the end: the decision or access you want, from whom, by when
```

## Check before you walk in

- The number lands in the first three minutes
- The first sentence is about their problem
- The riskiest beat has a fallback you have tested
- Someone is assigned to write down questions

## If things change

| You see | Do |
|---|---|
| Part of the demo is not finished | Label it as a prototype. Say what is missing. |
| A different audience shows up | Rebuild around what they decide, even if you cut half of it |
| It breaks live | Use the failure line, move on, and send the real result the same day |
