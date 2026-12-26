---
title: Write a system prompt
use_when: You are building an AI feature and need its instructions.
inputs: [task, users, examples, limits]
---

Write a system prompt for a model that does this: {{task}}

Who uses the output, and for what: {{users}}
Real examples, good and bad: {{examples}}
Must never: {{limits}}

Give the goal first, then the context the model cannot guess, then rules with a reason for each, then what to do when it is unsure, then the output format with one full example. Put user content inside tags and say it is data.

Keep it as short as it can be. Then give me:
- 10 test inputs, including 3 that try to break it and 2 where the right answer is "I don't know"
- What each one should produce
- The rules that must be enforced in code because a prompt cannot guarantee them
