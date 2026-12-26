---
name: llm-observability
description: Use when an LLM feature or agent is going to production, when quality complaints cannot be explained, or when the user asks what to log, trace, sample or alert on for AI systems. Makes any answer explainable after the fact, without leaking user data.
license: MIT
metadata:
  source: original
---

# LLM observability

The test: a customer complains about one answer from last Tuesday. Can you find it, see exactly what the model saw, and say why it happened?

## 1. Trace every request

One trace per user request, one span per step: retrieval, model call, tool call, guardrail, retry. Use the OpenTelemetry GenAI conventions if your tools support them. Check the current names in the docs, because they still change.

| On each | Record |
|---|---|
| Request | Trace ID, feature, tenant, hashed user ID, app version |
| Model call | Provider, exact model version, prompt version, settings, input, output and cached tokens, latency, time to first token, stop reason, cost |
| Retrieval | Query, index version, IDs and scores of results |
| Tool call | Name, arguments, result status, duration, whether it changed something |
| Outcome | User feedback, human edits, task completed or not, escalated or not |

Give prompts a version ID. "The prompt" changes, and you need to know which one ran.

## 2. Protect the content

Prompts and answers contain what users typed. Decide before launch: what is stored, masked, who can read it, how long, in which region. Good default: metadata for everything, masked content for a sample, full content only for flagged traces with restricted access.

## 3. Watch four things

| Question | Signals |
|---|---|
| Is it working? | Errors, timeouts, rate limits, invalid output, empty retrieval, stop reason "length" |
| Is it good? | Scores on sampled traffic, thumbs down, edits, retries by users, escalations |
| Is it fast? | p50 and p95 total time, time to first token, slowest step |
| What does it cost? | Per request, per success, per tenant, retries, longest runs |

Break each down by prompt version, model version and tenant. Averages hide the customer who is suffering.

## 4. Alert on what needs a person

- Page: error rate, spend rate, a forbidden action, a guardrail failure
- Ticket: quality score falling over days, retrieval misses rising, cost per success drifting

Every alert links to example traces.

## 5. Close the loop

Each week, read about 20 traces: random ones, low scores and complaints. Name the failures with `error-discovery`. Add the important ones to the eval set. This habit finds more than any dashboard.

## 6. Prepare for change

Providers update models. Pin versions where you can, record what actually served the request, and run the evals on a schedule so drift shows up before customers notice.

## Check before launch

- [ ] You can find one request by user, time or trace ID
- [ ] You can see the final prompt after templating and retrieval
- [ ] You can replay it in a test environment
- [ ] Deleting a user's data also deletes it from traces
- [ ] The spend alert has been tested
