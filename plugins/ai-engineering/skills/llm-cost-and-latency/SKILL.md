---
name: llm-cost-and-latency
description: Use when an LLM feature is too slow or too expensive, when choosing a model size, or before scaling traffic. Measures where time and tokens go, applies the cheapest fix first and proves quality did not drop.
license: MIT
metadata:
  source: original
---

# LLM cost and latency

Do not switch to a smaller model first. Most waste is in what you send and how often you send it.

## 1. Measure

For 100 or more real requests: input, output and cached tokens, calls per task, retries, time per step, time to first token, and the share of results that were usable.

`cost per success = total cost / usable results`

Optimize that number. Look up current prices and limits in the provider's docs and write down the date.

## 2. Get a quality baseline

Run the evals before you change anything. Without them you cannot tell cheaper from worse. Use `eval-harness`.

## 3. Work down the list

Stop when you reach the target.

| Step | Helps | How |
|---|---|---|
| 1. Do not call | Cost, time | Rules, a lookup or a cache for exact repeats |
| 2. Fix retries | Cost, time | Schema output, better errors, backoff. Failed calls are pure waste. |
| 3. Send less | Cost, time | Fewer and better passages, trimmed history, no unused tool definitions |
| 4. Ask for less | Cost, time | Shorter output, IDs instead of repeated text. Output is usually slower and dearer than input. |
| 5. Prompt caching | Cost, time | Fixed content first, changing content last. Watch the hit rate. |
| 6. Run steps in parallel | Time | Independent retrieval, tools and checks |
| 7. Stream | Perceived time | Show the first useful words early |
| 8. Batch processing | Cost | Work that can wait |
| 9. Lower the thinking effort | Cost, time | Only where evals hold |
| 10. Route by difficulty | Cost | Small model first, larger one when a check fails. Include the cost of the second call. |
| 11. Fine-tune | Cost, time | High volume and a stable task only. It adds upkeep. |

## 4. Change one thing at a time

After each: cost per success, p50 and p95, and eval scores against the baseline. Keep it only if quality stays within the range you agreed.

## 5. Put a ceiling on it

Limits per user, per run and per day. A maximum number of steps. An alert on spend per hour. Know what happens at the provider's rate limit before your users find out: queue, degrade or refuse.

## Report

| Change | Cost per success | p95 | Quality | Keep |
|---|---|---|---|---|
| Baseline | | | | |

Then: total saving at current volume, what is next on the list, and what you decided not to do.
