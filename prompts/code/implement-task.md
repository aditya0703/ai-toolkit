---
title: Implement one task
use_when: You have a small, clear task and want a tested change.
inputs: [task, acceptance_criteria, constraints]
---

Implement this task: {{task}}

Done means:
{{acceptance_criteria}}

Constraints: {{constraints}}

Read the surrounding code first and follow its patterns. Write a failing test for each criterion, then the smallest change that passes. Run the whole test suite, the linter and the type checker.

If a criterion is unclear or conflicts with the code, stop and ask instead of guessing. Do not fix unrelated problems. List them.

Finish with: what changed by path, the command and result for each criterion, decisions you made, and anything you did not verify.
