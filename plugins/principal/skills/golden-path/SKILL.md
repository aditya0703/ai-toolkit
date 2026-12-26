---
name: golden-path
description: Use when several teams solve the same problem differently, when the user wants an engineering standard, paved road, template or platform default, or when an existing standard is ignored. Designs a default that is easier to follow than to avoid.
license: MIT
metadata:
  source: original
---

# Golden path

A standard works when doing the right thing is less effort than the alternative. If it needs policing, fix the path.

## 1. Check that it is needed

- At least three teams have the same need now, not in theory
- The differences cost something: incidents, slow onboarding, repeated work, audit findings
- One of them already has a version that works

If fewer than three teams need it, write a guide and wait.

## 2. Start from the best one you have

Find the team that solved it well. Extract, do not invent. List what the others need that it lacks, and what they do only out of habit.

## 3. Define the path

| Part | Contents |
|---|---|
| Promise | "New service in production in a day, with sign-in, logs, alerts and rollback." |
| Default | Template, module, workflow or agent skill that does it |
| Escape hatch | What you may change freely, what needs a conversation, and with whom |
| Checks | What is enforced by CI, and the message that explains how to fix it |
| Support | Who owns it, how to get help, how changes are announced |
| Upgrade | How existing users get improvements without starting over |

Enforce only what would hurt other people if it were wrong: security, data, shared contracts. Leave the rest as a default.

## 4. Prove it on two teams

One that is friendly and one that is not. Sit with them. Count the minutes to the first working result and every question they ask. Each question is a defect in the path.

## 5. Roll it out

- New work uses it by default.
- Existing work moves when it is touched, or when there is a deadline with a reason.
- Do the first migrations with the teams. Do not send a ticket.

## 6. Measure

Share of new work on the path, time to first deploy, number of exceptions and their reasons, incidents on and off the path. Many similar exceptions mean the path is wrong.

## 7. Retire it

Every standard has an owner and a review date. When a better option exists, say so, provide the move, and remove the old one. Two golden paths are no golden path.

## If a standard is being ignored

Ask three teams why before you enforce anything. Usual answers: they never heard of it, it does not fit a real need, it is slower than what they had. Each needs a different fix. None of them is a stricter rule.
