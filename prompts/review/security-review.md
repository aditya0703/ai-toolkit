---
title: Security review
use_when: A change touches auth, input, files, secrets, payments or an AI feature.
inputs: [change, data_and_users]
---

Review this for security problems: {{change}}

Data involved and who may see it: {{data_and_users}}

Find where untrusted input enters and follow it to every place it is used: queries, shell, file paths, HTML, URLs, templates, prompts. Check that access is verified on the object and not only on the route. Look at secrets, logs, error messages, new dependencies and pipeline permissions. If a model reads outside text, ask what that text could make it do.

For each finding, write the attack as steps a real person could follow, then impact, fix and a test that proves the fix. If there is no attack path, list it separately as hardening advice. Do not repeat any secret you find. Say where it is and that it must be rotated.
