---
title: Quick threat model
use_when: You have 15 minutes to find the biggest security risks in a design.
inputs: [design]
---

Do a quick threat model of this design.

{{design}}

1. List what an attacker would want and the points where data or control crosses from someone we trust less.
2. Write the five most realistic attacks as concrete steps, not as categories. Include one by a logged-in user against another customer, and one through text a model reads, if a model is involved.
3. For each: impact, how easy it is, the strongest cheap control, and a test that proves the control works.
4. Name the assumption that would hurt most if it were wrong.

Say what you could not assess from this description.
