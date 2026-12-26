---
name: system-design
description: Use when designing a new system or service, or a major change to one, and the user needs an end-to-end design with requirements, components, data, failure behavior and trade-offs. For a change that fits in two pages use design-doc. For one decision use adr.
license: MIT
metadata:
  source: original
---

# System design

A design is a set of promises about behavior under load, failure and change. Boxes and arrows come last.

## 1. Pin the requirements

Write numbers. Where nobody knows, write an assumption and what would change if it is wrong by ten times.

| Quality | Question |
|---|---|
| Load | Requests per second at peak, growth, read to write ratio, largest single tenant |
| Latency | p50 and p99, measured where? |
| Availability | What does an hour down cost? Which part may degrade instead? |
| Durability | How much data may be lost? How fast must it come back? |
| Consistency | Who sees stale data, for how long, and does it matter? |
| Security | Data classes, tenants, regions, who may see what |
| Change | What is most likely to change in the next year? |
| Team | Who builds it, who runs it, what do they already know? |

Three to five of these will shape the design. Name them. Ignore the rest on purpose.

## 2. Do the arithmetic

Peak load, storage per year, bandwidth, connections, and tokens if a model is involved. Ten lines of estimation removes most bad options. Use `cost-and-capacity` for the full version.

## 3. Model the data first

- Entities, their owner and the system of record for each
- Access patterns with rates. The top three decide the store.
- What is derived, and how to rebuild it
- Retention, deletion and region

## 4. Draw two different designs

Not two versions of one idea. For each:

- Components, and the constraint that makes each one necessary. No constraint, no component.
- Contracts between them. Use `api-and-interface-design`.
- One write and one read traced end to end
- What happens when each dependency is slow, down, or answers twice

Start with one deployable and clear modules. Split out a service only when a team boundary or a measured limit forces it.

## 5. Walk the failures

| Failure | User sees | System does | Detected by | Recovered by |
|---|---|---|---|---|

Cover at least: dependency down, dependency slow, duplicate delivery, partial write, bad deploy, one tenant using everything, lost region if it matters. Use `threat-model` for hostile failures.

## 6. Decide

Compare the two on the qualities from step 1 only. Recommend one, say what it gives up, and say what evidence would reverse the choice. Record hard-to-undo parts with `adr`.

## 7. Plan the first slice

The thinnest path that exercises the riskiest assumption in a real environment. If it fails, the design changes while it is still cheap.

## Output

Problem, requirements with numbers, design with one `c4-diagram`, data model, failure table, alternatives with reasons, rollout and rollback, open questions with owners.

## Warning signs

- A component is there because "we will need it later"
- No number appears before the first box
- Every dependency is assumed to be up
- The rejected option was never a real one
