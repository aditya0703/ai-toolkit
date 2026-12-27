---
title: Set up an agent for Cloudflare
use_when: You need to configure a coding agent with Cloudflare skills and the Cloudflare MCP server.
inputs: [agent, config_path]
---

Set up {{agent}} for Cloudflare using the current official instructions at https://developers.cloudflare.com/agent-setup/prompt.md.

Target config path: {{config_path}}

1. Identify the exact setup section for {{agent}}.
2. Install Cloudflare skills using the command for that agent.
3. Add or update the Cloudflare MCP server at https://mcp.cloudflare.com/mcp without duplicating an existing entry or overwriting unrelated settings.
4. Preserve credentials and ask for browser OAuth only when the login step needs the user.
5. Report the commands run, the files changed, whether authentication completed, and the reload or restart step.
6. Treat the optional `cf` CLI separately: ask before installing it globally.

Do not claim success from a config edit alone. Do not put API tokens or other secrets in the config, repository, or report.
