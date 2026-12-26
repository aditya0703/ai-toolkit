---
name: tech-debt-portfolio
description: Use when a team needs to decide which technical debt to pay down, justify the time to leadership, or stop an endless cleanup list. Measures the interest each item costs, ranks by return and gives a plan with a clear "not now" list.
license: MIT
metadata:
  source: original
---

# Tech debt portfolio

Debt is only worth paying when the interest costs more than the repayment. Ugly code that nobody touches is not a priority.

## 1. Collect with evidence

Pull from where the pain shows up, not from opinions:

- Files changed most often, crossed with bug fixes: `git log --since="6 months ago" --name-only --pretty=format: | sort | uniq -c | sort -rn | head -40`
- Incidents and pages, by component
- Slow or flaky CI, long-running reviews, hard-to-estimate areas
- End-of-life runtimes, unsupported dependencies, open security advisories
- Where new people get stuck

## 2. Describe each item as a cost

Weak: "The billing module is a mess."
Better: "Every pricing change touches 14 files and needs two weeks. We made 6 last year, and 3 caused incidents."

| Item | Evidence | Interest per quarter | Cost to fix | Risk of fixing | Trend | Deadline |
|---|---|---|---|---|---|---|

Interest is time lost, incidents, delayed work or exposure. Give a range. Say how you got it.

## 3. Sort into four groups

- **Forced:** has a date. End of life, compliance, a scaling limit you will hit. Plan backwards from the date.
- **Pays back:** interest over a year clearly exceeds the fix. Rank by return, then by risk.
- **Pay as you go:** fix it when you are in that file anyway. Write the rule, not a project.
- **Leave it:** stable, rarely touched or about to be retired. Write down why, so it stops coming back.

Most items belong in the last two.

## 4. Plan the top three

For each: the smallest step that delivers value alone, how you will know the interest dropped, an owner, and what makes you stop halfway. Avoid rewrites that pay back only at the end. Use `deprecation-and-migration` for moves and `test-gap-audit` before touching untested code.

## 5. Say it to leadership

Talk about what they get: "Pricing changes drop from two weeks to three days. It costs one engineer for six weeks and pays back in the second quarter." Give the choice, including the cost of waiting. Do not say "refactoring" without a result attached.

## Review

Every quarter: did the interest actually drop? If a finished item did not pay back, say so and adjust how you estimate.
