---
name: agent-design
description: Use when deciding whether something should be an agent, a workflow or a single model call, or when designing an agent's tools, context, memory, limits and human approvals, or when an agent loops, picks wrong tools or costs too much.
license: MIT
metadata:
  source: original
---

# Agent design

Give the model the least freedom that still solves the problem. Freedom costs money, time and predictability.

## 1. Choose the shape

| If | Use |
|---|---|
| The steps are known and always the same | Plain code, with a model call where language is involved |
| One question, one answer | A single call, with retrieval if it needs facts |
| Known steps, but each needs judgment | A workflow: fixed order, checks between the steps |
| Input falls into clear types | A router in front of separate paths |
| The steps depend on what is found along the way | One agent with tools |
| Parts are really independent, or need separate permissions or context | Several agents with one lead |

Start one row higher than you think. Move down when a measured failure forces you.

## 2. Define the job

- What starts it, what "done" looks like, and how code can check that
- What it may read, what it may change, and what it must never do
- What it does when it is stuck. "Ask" and "stop" need to be real options.

## 3. Design the tools

Tools decide quality more than the prompt does.

- One tool per task a person would name: `find_customer_orders`, not `http_get`.
- Say when to use it and when not to. Two tools that sound alike will be mixed up.
- Few parameters, with clear names and enums. Make wrong calls impossible where you can.
- Return what the next decision needs, not the raw response. Page large results.
- Errors say what to try next.
- Mark which tools change something. Make those safe to repeat, and enforce limits inside the tool, not in the prompt.

## 4. Manage the context

- Always there: goal, rules, what tools exist
- Fetched when needed: documents, records, history
- Written down outside the chat: plan, findings, decisions. Long runs lose their memory.
- Trim old tool output first.

Use `context-engineering` for more.

## 5. Set the limits in code

Maximum steps, time, spend and retries. A check that notices the same call repeated. A kill switch that needs no deploy. Use `guardrails` and `unattended-readiness`.

## 6. Decide where people approve

| Action | Approval |
|---|---|
| Read, draft, suggest | None |
| Change that is easy to undo | Log it, review samples |
| Hard to undo, costs money or reaches a customer | Before each one, showing exactly what will happen |

Too many approvals get clicked through. Ask only when it matters.

## 7. Prove it

Build about 20 real tasks before tuning. Score the end state and the path: right tools, no forbidden action, cost, steps. Run each several times. Use `eval-harness`. Then roll out with `rollout-runbook`.

## If it already misbehaves

Read five full traces before changing anything.

| Trace shows | Fix |
|---|---|
| Wrong tool | Names and descriptions, or remove one |
| Right tool, wrong arguments | Schema, enums, an example in the description |
| Loops | Error messages that do not help, no stop condition |
| Forgets the goal | Too much tool output, no written plan |
| Says it is done when it is not | Check the end state in code |
| Several agents contradict each other | Shared state is missing, or it should be one agent |
