# Security

Skills and agents are instructions that run with your permissions. Read a skill before you install it, including its scripts.

## What this repo does

- Copied skills are pinned to a commit and scanned for hidden characters and secrets by `tools/validate.py`.
- Bundled scripts were read before they were added. None is run on install.
- Review agents have no edit or shell tools.
- No pack includes hooks or MCP servers.

## What it does not do

It cannot stop a model from following bad instructions in a file or web page you give it. Keep approval prompts on for commands, network access and anything that changes a customer system.

## Report a problem

Use GitHub's private vulnerability reporting on this repository. Do not open a public issue.
