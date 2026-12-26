---
name: environment-assessment
description: Use before building or deploying in a customer's environment, when the user asks what to check first, needs an access or readiness list, or a project is stuck on access, network, data or security approval. Finds the blockers with the longest lead time while there is still time to clear them.
license: MIT
metadata:
  source: original
---

# Environment assessment

Projects in customer environments rarely slip because of code. They slip because an access request took three weeks and nobody filed it. Find those first.

## Rules

- Read only. Do not change, install or scan anything without written permission for that action.
- Mark every answer **seen** (you checked it), **told** (by whom) or **unknown**.
- Never record a secret. Record where it lives and who grants it.
- If the customer's rules on sending data to an AI model are unknown, find out before you load their code or data.

## Steps

1. **Draw the path.** One request, from the user to the last system it touches and back. Every arrow is something that can be blocked.
2. **Work through the seven areas** below. Copy [the worksheet](assets/worksheet.md).
3. **Prove each arrow.** From the machine that will run in production, not from your laptop: resolve the name, open the connection, authenticate, read one record. Use `connectivity-triage` when one fails.
4. **Rank the gaps** by lead time, not by difficulty.
5. **File the slow ones today.** Draft the request with the exact ports, scopes, accounts and reason, so it is not bounced.

## Seven areas

| Area | Ask | Usual surprise |
|---|---|---|
| **Runtime** | Where will this run? Who patches it? What can it install? | No outbound internet, so package installs fail |
| **Network** | Proxy, TLS inspection, allowlists, private DNS, egress rules | A corporate root certificate your client does not trust |
| **Identity** | SSO, service accounts, who approves, how long tokens live | Service accounts need a quarterly review board |
| **Data** | System of record, owner, volume, freshness, quality, personal data, region | The "live" table is a nightly copy |
| **AI use** | Which models and regions are approved, retention, logging, who signs off | The model is approved but not for this data class |
| **Change control** | Freeze windows, approval boards, required evidence, environments | A year-end freeze lands on your go-live date |
| **Operations** | Who gets paged, where logs go, support hours, escalation | Nobody owns it after you leave |

## Report

```
Ready to build: yes | yes, with limits | no
Longest lead item: <what> - <owner> - <date needed>

| Gap | Blocks | Customer owner | Ask filed | Needed by | Workaround |
|---|---|---|---|---|---|

Proved from the target environment: <list, with date>
Told but not proved: <list, with who said it>
Unknown: <list>
```

## Stop

Do not promise a go-live date while network path, identity or data access is only **told**. Say which one is open and what it could cost.
