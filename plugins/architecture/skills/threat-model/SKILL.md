---
name: threat-model
description: Use when designing or changing something that handles user input, money, personal data, credentials, multiple tenants or an AI agent with tools, or when a security review is coming. Finds realistic attacks with STRIDE, ranks them and turns the top ones into tests.
license: MIT
metadata:
  source: original
---

# Threat model

Answer four questions: what are we building, what can go wrong, what will we do about it, and did we do it well enough?

Do it while the design can still change. One hour on a whiteboard finds more than a week of scanning afterwards.

## 1. Draw what matters

A data flow sketch with: people, processes, stores, external systems, and the arrows between them. Then mark:

- **Trust boundaries.** Every place where data or control crosses from someone you trust less.
- **Assets.** What an attacker wants: data, money, access, compute, reputation.
- **Assumptions.** "The internal network is trusted" is an assumption, and often a wrong one.

## 2. Ask STRIDE at each boundary

| | Ask | Typical control |
|---|---|---|
| **S**poofing | Can someone pretend to be this caller? | Authentication, mutual TLS, signed requests |
| **T**ampering | Can data change on the way or at rest? | Integrity checks, parameterized queries, least-privilege writes |
| **R**epudiation | Could someone deny doing it? | Append-only audit log with identity |
| **I**nformation disclosure | Who else can read this, including in logs and errors? | Authorization on the object, encryption, redaction |
| **D**enial of service | What is the cheapest request that costs us the most? | Limits, quotas, timeouts, cost caps |
| **E**levation of privilege | Can a normal user reach an admin action or another tenant? | Server-side checks on every object, deny by default |

## 3. If an AI model is involved

- Which text can reach the model that you did not write? Tickets, email, web pages, files, tool results.
- If that text gives orders, what could the model do with the tools and data it has? Assume it will obey.
- Private data, untrusted content and a way to send data out should not meet in one agent without a human step between them.
- Where does model output get executed or rendered? Treat it as user input.
- What does a loop cost before someone notices?

Use `guardrails` for the controls.

## 4. Write attacks, not categories

> A support user changes `account_id` in the export URL and downloads another tenant's invoices, because the endpoint checks login and not ownership.

If you cannot write the steps, it is not a finding yet.

## 5. Rank and decide

Rank by impact and by how easy it is for a realistic attacker. For each one: **fix**, **reduce**, **transfer** or **accept**. Accepting needs a named person and a review date.

## 6. Turn it into checks

Every threat you fix gets a test that fails without the fix. Every threat you reduce gets an alert.

## Output

| ID | Attack | Boundary | Impact | Ease | Decision | Control | Test or alert | Owner |
|---|---|---|---|---|---|---|---|---|

Plus the diagram, the assumptions, and what you did not cover.

Update it when a boundary, a data class or an agent tool is added.
