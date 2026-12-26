---
name: build-vs-buy
description: Use when choosing between building something, buying a product, using open source or using a managed service, or when comparing vendors. Compares full cost, fit, lock-in and exit over a fixed period, and ends in a recommendation with a trial plan.
license: MIT
metadata:
  source: original
---

# Build vs buy

The build option always looks cheaper on day one. The buy option always looks simpler before the integration. Price both honestly.

## 1. Is it what makes you different?

If customers choose you because of this, lean toward build. If they would only notice when it breaks, lean toward buy. Say which it is, and who decided.

## 2. Write the must-haves first

Five to eight, agreed before anyone looks at products. Each one is testable. Include data location, sign-in, audit, API limits and exit. Any option that fails a must-have is out, however good the rest is.

## 3. List real options

At least: do nothing or extend what you have, open source you run yourself, a managed service, a commercial product, and building the smallest version that meets the must-haves.

## 4. Cost over three years

| | Build | Open source | Buy |
|---|---|---|---|
| First version (people x weeks) | | | |
| Integration and migration | | | |
| Licence or usage at likely and high volume | | | |
| Running it: on-call, upgrades, security, support | | | |
| Cost of delay until it is live | | | |
| Leaving: data export, rewrite, contract | | | |

Keeping something alive often costs more than writing it. Use the team's own history for that number. Look up prices now and record the date. Mark list prices as list prices.

## 5. Look for the trap

- **Build:** Who maintains it when the author leaves? What will be asked for next?
- **Open source:** Release activity, number of maintainers, license, how security fixes arrive
- **Buy:** Price at ten times the volume, limits, roadmap promises you depend on, what happens if they are acquired or shut down
- **All:** What is hard to undo, and how long would leaving take?

## 6. Try the riskiest part

Before deciding, spend a few days testing the top one or two against your data and your sign-in, on the must-have you doubt most. A vendor demo is not a test.

## 7. Recommend

```
Recommend: <option>, because <the one or two reasons that decide it>
Three-year cost: <range> vs <range>
We give up: <what>
Exit: <how, how long, how much>
Revisit if: <volume, price, date>
Not verified: <claims taken from the vendor>
```

Put the seams where you would swap it out: keep your own data model and wrap the vendor behind your own interface. Record the choice with `adr`. Contract and license terms need a lawyer.
