---
title: Find the root cause
use_when: Something fails and you do not know why.
inputs: [symptom, recent_changes, already_tried]
---

Find the root cause of this problem. Do not fix it yet.

Symptom: {{symptom}}
Recent changes: {{recent_changes}}
Already tried: {{already_tried}}

1. Reproduce it, or tell me exactly what data you need to do so.
2. List up to three hypotheses that explain every part of the symptom.
3. For each, run the cheapest check that could prove it wrong.
4. Narrow down until you can name one cause.

Answer with: the cause in one sentence, the evidence, why our tests or alerts missed it, and fix options from smallest to largest with their risk. If the evidence is not enough, say what is missing. Do not guess.
