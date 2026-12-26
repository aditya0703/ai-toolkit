---
title: Check AI-written code
use_when: An assistant wrote code and you need to know if you can trust it.
inputs: [code_or_diff, request]
---

An AI assistant wrote this code. The request was: {{request}}

<code>
{{code_or_diff}}
</code>

Look for the mistakes assistants typically make:
- Functions, options or packages that do not exist in the installed version. Check, do not assume.
- Requirements quietly dropped, or extra features nobody asked for
- Tests that pass without testing anything, or tests that were weakened
- Errors swallowed, defaults that hide failures, placeholders left in
- Code that duplicates something the repo already has
- Comments or summaries that claim more than the code does

List what you verified and how, what is wrong with file and line, and what I should test by hand.
