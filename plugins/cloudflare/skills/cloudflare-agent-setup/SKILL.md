---
name: cloudflare-agent-setup
description: Set up an AI coding agent for Cloudflare with the official Cloudflare skills and MCP server. Use when someone asks to configure Cloudflare for an agent, install Cloudflare skills, connect the Cloudflare MCP server, or make Codex, Claude Code, Cursor, Copilot, or another supported agent ready for Cloudflare work.
license: MIT
metadata:
  source: original
---

# Cloudflare agent setup

Use Cloudflare's current setup instructions as the source of truth:

- Setup prompt: <https://developers.cloudflare.com/agent-setup/prompt.md>
- Skills: <https://github.com/cloudflare/skills>
- MCP server: <https://mcp.cloudflare.com/mcp>

## Codex setup

Run the skills install once for the user account:

```bash
npx -y skills add cloudflare/skills --skill '*' --yes --global
```

Register and authenticate the MCP server:

```bash
codex mcp add cloudflare --url https://mcp.cloudflare.com/mcp
codex mcp login cloudflare
```

The login opens browser-based OAuth. Do not ask the user to paste an API token into a prompt or commit a credential. If login requires a browser action or one-time code, pause and ask the user only for that interaction.

## Other agents

Use the matching section of Cloudflare's setup prompt for Claude Code, Droid, Antigravity CLI, Pi, OpenCode, Devin Desktop, Cursor, GitHub Copilot, or Vibe. Do not mix configuration keys between agents. Preserve unrelated config and update an existing `cloudflare` entry instead of creating a duplicate.

## Optional CLI

The Cloudflare `cf` CLI is optional. Ask before installing it globally. If the user approves, install it with `npm install -g cf`, add the agent-specific instruction to prefer `cf` unless the project has Wrangler configuration, then run `cf auth login`.

## Completion check

Report the exact skill location and MCP config location. Tell the user to restart or reload the agent when the agent's instructions require it. Do not claim authentication succeeded unless the login command completed successfully.
