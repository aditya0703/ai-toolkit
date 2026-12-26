---
title: Refactor without changing behavior
use_when: Code works but is hard to change.
inputs: [code_or_path, pain]
---

Refactor {{code_or_path}}. What hurts today: {{pain}}

Behavior must stay the same, including errors, order, logging and edge cases.

First, tell me which behavior is covered by tests and which is not. Add tests for what is not covered before you change anything. Then work in small steps and run the tests after each one.

Fix only what causes the pain above. When you are done, show me what is easier now, with an example. If the code is already fine, say so.
