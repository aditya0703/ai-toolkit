---
name: cost-and-capacity
description: Use when estimating what a system will cost or how far it scales, comparing hosting or model options on cost, preparing for a load increase, or explaining a surprising bill. Builds a small model with stated assumptions and finds the number that matters most.
license: MIT
metadata:
  source: original
---

# Cost and capacity

The goal is not a precise figure. It is to know which assumption decides the answer.

## 1. Pick the unit

Cost per thing the business counts: per order, per document, per active customer, per resolved ticket. A monthly total hides whether growth helps or hurts.

## 2. Model demand

| Input | Low | Likely | High | Source |
|---|---|---|---|---|
| Units per day | | | | |
| Peak to average ratio | | | | |
| Work per unit (requests, rows, tokens) | | | | |
| Data kept per unit, and for how long | | | | |
| Growth per year | | | | |

Mark each source as measured, told or assumed.

## 3. Find the first limit

Walk the request path and compare peak demand with what each part can do: compute, memory, connections, database writes, queue drain rate, third-party rate limits, model tokens per minute, people who review.

`headroom = capacity / peak demand`. The smallest one is your real capacity. Rate limits and human review are often it.

## 4. Price it

- Look up current prices from the provider's page and record the date. Do not use remembered prices.
- Include what people forget: data transfer, logs and metrics, idle environments, backups, support plans, retries, and the time of people who run it.
- Split fixed from per-unit cost.

For model calls:

`cost per unit = calls x (input tokens x input price + output tokens x output price) x (1 + retry rate)`

Then divide by the share of results that are actually usable. A cheap model that needs rework is not cheap.

## 5. Test the answer

Change each input to its low and high value, one at a time. The input that moves the result most is the one to measure next. If the decision flips inside the range, say so. That is the finding.

## 6. Report

```
Answer: about <x> per <unit>, <y> per month at likely volume
Range: <low> to <high>, driven mostly by <input>
First limit: <part>, at <n> times today's peak
Cheapest useful change: <what>, saves about <amount>, costs <effort or risk>
Prices checked: <date and source>
Not included:
```

Show the arithmetic or attach the sheet. A number nobody can check will not survive the meeting.

## Cutting cost

In this order: stop doing work nobody uses, stop doing the same work twice, do it smaller, do it later, then negotiate the price. Check the effect on reliability and quality before and after.
