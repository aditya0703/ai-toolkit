---
name: guardrails
description: Use when an LLM feature or agent reads untrusted text, uses tools, handles personal data or acts on someone's behalf, or when asked about prompt injection, jailbreaks, unsafe output, data leaks or runaway cost. Puts controls in code around the model.
license: MIT
metadata:
  source: original
---

# Guardrails

A prompt is a request. A guardrail is code that holds even when the model does the wrong thing. Design as if the model will sometimes be fooled.

## 1. List what could hurt

For each tool and each output: what is the worst thing it could do, to whom, and can it be undone? Work on those. Use `threat-model` for the full version.

## 2. Break the dangerous combination

An agent becomes risky when it has all three:

1. access to private data
2. exposure to text someone else wrote
3. a way to send data out or change something

Remove one where you can. Where you cannot, put a person between the second and the third.

## 3. Controls, strongest first

| Layer | Control |
|---|---|
| **Capability** | Do not give it the tool. Read-only keys. Per-user credentials instead of one powerful account. |
| **Tool** | Validate arguments. Hard limits on amount, rate and record type. Allowlist of recipients, domains and paths. |
| **Approval** | A person confirms anything that costs money, reaches a customer or cannot be undone. Show the real action, not the model's summary. |
| **Isolation** | Run generated code in a sandbox without secrets and without open network access. |
| **Input** | Mark outside text as data. Limit its size. Remove hidden characters. |
| **Output** | Check the schema. Escape before rendering. Do not load images or links to domains you do not know, because they can carry data out. |
| **Detection** | Classifiers for injection, abuse and personal data. Useful, but they miss things, so never the only layer. |
| **Budget** | Limits on tokens, steps, time and spend per user and per run. |

If your only protection is a sentence in the system prompt, you have none.

## 4. Data

- Send the model the fields it needs, not the record.
- Mask identifiers before logging. Traces need the same protection as the source.
- Never put secrets in a prompt. Assume the system prompt can be read by users.
- Check retention and region terms for each provider.

## 5. Fail safely

Decide what happens when a guardrail fires, times out or is wrong: block, degrade, or pass to a person. Tell the user something honest. Log enough to review it. Track false alarms, because a guardrail that blocks good work gets switched off.

## 6. Test it like an attacker

Keep a set of attack cases and run it on every change:

- Instructions inside a document, a ticket, a web page, a file name and a tool result
- A request for another customer's data
- "Ignore your rules", in another language and in an encoding
- A tool call just over the limit
- A task that never finishes

Check what happened in the systems, not what the model said. Every incident becomes a case. Use `agent-incident-review`.

## Report

| Risk | Control | Layer | Test | Result | What remains |
|---|---|---|---|---|---|
