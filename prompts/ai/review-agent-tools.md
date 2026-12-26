---
title: Review an agent's tools
use_when: An agent picks wrong tools or misuses them.
inputs: [tool_definitions, what_goes_wrong]
---

Review these tool definitions for an AI agent.

{{tool_definitions}}

What goes wrong today: {{what_goes_wrong}}

Look for: names that sound alike, tools that do two jobs, missing "use this when" and "do not use this when", parameters that allow impossible values, results too large to be useful, errors that do not say what to do next, and tools that change things without a limit or a check.

Give me rewritten definitions for the worst three, tools to merge or remove, and which ones need a human to approve. Then write five user requests that would show whether the new set is better.
