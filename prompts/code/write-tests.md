---
title: Write tests that catch bugs
use_when: Coverage is thin or tests pass while bugs get through.
inputs: [code_or_path, risk]
---

Write tests for {{code_or_path}}. What worries me most: {{risk}}

1. List the behaviors that matter: normal use, boundaries, errors, permissions, concurrency.
2. Mark which ones existing tests would really catch. A test counts only if breaking the behavior turns it red.
3. Write the missing tests at the lowest level that proves the behavior. Follow the style in this repo.
4. For the two most important tests, break the code on purpose, show the test failing, then restore the code.

Do not assert on mocks. Do not change product code. If you find a bug, report it.
