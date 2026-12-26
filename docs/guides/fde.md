# Guide: forward deployed engineer

Install `core` and `field-engineering`. Add `ai-engineering` if you ship an AI feature.

## One engagement, start to finish

| Stage | Say something like | Skill | You leave with |
|---|---|---|---|
| Before the first call | "Prep me for Thursday with their claims team. They want a chatbot." | `discovery` | Likely causes, questions, one next step |
| Someone else has the answers | "Their security lead never joins. Get this from her in writing." | `to-questionnaire` | A short questionnaire |
| Is it worth it | "The CFO asks what 400k buys." | `value-case` | A model with the assumption that matters most |
| Before building | "We build in their private cloud next week. What do I check?" | `environment-assessment` | Blockers by lead time, access requests to file today |
| Agree the work | "Turn this into a six-week pilot scope." | `scope-engagement`, `estimate` | Outcomes, out of scope, what they owe you |
| Agree on success | "Nobody wrote down what success means." | `pilot-scorecard` | Decision, baseline, floors, stop conditions |
| Connect | "The SAP call times out and we don't know if it went through." | `enterprise-integration` | A tested integration with safe retries |
| They want more | "Now they want SSO by the same date." | `scope-change` | A trade, as a drafted reply |
| Show it | "Ten minutes with the COO on Tuesday, half of it is flaky." | `demo-prep` | Five beats, one number, a fallback |
| Decide | "The pilot is over. Present it to the steering committee." | `readout` | A recommendation, missed targets first |
| Go live | "When can the agent act on its own?" | `rollout-runbook` | Stages, exit checks, kill switch |
| Regulated customer | "A bank's risk team meets in two weeks." | `regulated-readiness` | Evidence and gaps |
| Leave | "Their team runs this from next month." | `handover` | Docs their on-call has tested |
| Learn | "Third customer with the same workaround." | `field-productization` | A case for the product team |

For work across several of these, pick the `field-engineer` agent.

## Rules it follows

- It drafts. You send.
- It asks about the customer's AI and data rules before it loads their code or data.
- It marks what was seen, what someone said and what is assumed.
- It does not promise dates, prices or features.

`regulated-readiness` quotes laws and dates collected by its upstream author. Check them with the customer's compliance team before you rely on them.
