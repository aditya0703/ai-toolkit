---
name: pilot-scorecard
description: Use when planning, running or judging a customer pilot or proof of concept, when success criteria are missing or vague, or when someone asks whether the pilot worked. Fixes the decision, the measures and the date before the pilot starts, then scores it honestly.
license: MIT
metadata:
  source: original
---

# Pilot scorecard

A pilot exists to make one decision. If nobody has agreed what result leads to yes, the pilot never ends.

## Before it starts

Copy [the scorecard](assets/scorecard.md) and fill it in with the customer. All of these must be settled before day one:

1. **The decision.** "If we hit these numbers by this date, <person> will <buy, roll out, stop>." Name the person.
2. **The baseline.** Measure today's process on the same kind of work. Without it, no result means anything.
3. **Three to five measures.** At least one for value, one for quality, one for safety or trust. Each has a floor, a target, who measures it and where the data comes from.
4. **Guardrails.** Results that stop the pilot at once, whatever else it scores.
5. **The sample.** Real cases, real users, including hard ones. Say how many, and why that is enough to tell a difference.
6. **What is not being tested.** Scale, other regions, other teams.
7. **What happens after yes.** Budget, owner, path to production. A pilot that succeeds and has no next step has failed.

If a floor cannot be measured, it is not a criterion. Replace it.

## Picking measures

| Weak | Better |
|---|---|
| Users like it | 8 of 10 pilot users choose it over the old way in week 3 |
| Saves time | Median handling time from 14 to under 9 minutes, same case mix, rework included |
| Accurate | Correct on all of 4 tries for 85% of cases, zero critical errors |
| Adopted | 60% of eligible cases go through it without a reminder |

For AI systems, get quality numbers from `eval-harness`. One demo run is not a measurement.

## While it runs

- Log every case, including those that were skipped or handled by hand. Skipped cases are usually the hard ones.
- Review weekly against the scorecard. Do not change a floor. If it was wrong, say so, date it and get the customer's agreement in writing.
- Watch for help the pilot will not have later: your team fixing data by hand, a power user carrying everyone.

## Scoring

Score each measure **met**, **missed** or **cannot tell**, with the number and the sample size. Then recommend one:

- **Go:** every floor met, no guardrail hit.
- **Go, narrower:** floors met for a clear subset. Name the subset.
- **Extend once:** exactly one question is open, and you can say what data closes it and by when.
- **Stop:** a floor missed with no credible fix, or a guardrail hit. Say what was learned.

Present it with `readout`. Report missed measures first. The customer already knows about them.

## Warning signs

- Success criteria appear after the results do
- "Positive feedback" is the headline
- The comparison is against no process at all
- The person who decides has not seen the scorecard
