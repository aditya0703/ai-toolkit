---
name: toolkit-guide
description: Use when the user asks what this toolkit can do, which agent, skill or prompt fits a job, how to start as a developer, FDE, architect or principal engineer, or which pack to install. Routes a need to the right asset.
license: MIT
metadata:
  source: original
---

# Toolkit guide

Find the one asset that fits and use it. Do not list everything.

## By job

| I need to | Use | Pack |
|---|---|---|
| Run a job with several agents | `orchestrate`, `track-work`, `handoff` | core |
| Turn an idea into a spec, then a plan | `spec-driven-development`, `writing-plans` | developer |
| Build it, or fix a bug | `test-driven-development`, `systematic-debugging` | developer |
| Understand a codebase I just joined | `acquire-codebase-knowledge` | developer |
| Review a change, or answer a review | `code-review-and-quality`, `receiving-code-review` | developer |
| Meet a customer about a problem | `discovery`, `to-questionnaire` | field-engineering |
| Check a customer environment before building | `environment-assessment`, `connectivity-triage` | field-engineering |
| Scope, estimate or change scope | `scope-engagement`, `estimate`, `scope-change` | field-engineering |
| Connect to customer systems | `enterprise-integration` | field-engineering |
| Run a pilot and decide on it | `pilot-scorecard`, `demo-prep`, `readout` | field-engineering |
| Go live, then hand over | `rollout-runbook`, `handover` | field-engineering |
| Design a system or record a decision | `system-design`, `adr`, `c4-diagram` | architecture |
| Find the threats or the cost of a design | `threat-model`, `cost-and-capacity` | architecture |
| Get many teams to agree | `rfc`, `design-review` | principal |
| Choose vendor or build, or rank tech debt | `build-vs-buy`, `tech-debt-portfolio` | principal |
| Design a prompt, agent or RAG system | `prompt-design`, `agent-design`, `rag-design` | ai-engineering |
| Know if an AI feature is good enough | `error-discovery`, `eval-harness`, `write-judge-prompt` | ai-engineering |
| Build or audit an MCP server | `mcp-builder`, `mcp-security-audit` | ai-engineering |
| Ship, watch or undo a release | `shipping-and-launch`, `slo-implementation`, `rollback` | platform |
| Make writing shorter or more human | `concise-output`, `humanizer` | core |

For anything else, search [the full catalog](references/catalog.md).

## How to answer

1. Work out the role and the stage. Ask one question only if two assets fit equally well.
2. Name one asset, why it fits, and an example of what to type.
3. If the pack is not installed, give the install command for the user's tool:
   - Claude Code: `/plugin install <pack>@ai-toolkit`
   - Copilot CLI: `copilot plugin install <pack>@ai-toolkit`
4. If nothing fits, say so. Suggest the closest one and what it will not cover.
