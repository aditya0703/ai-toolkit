# ai-toolkit

Agents, skills, prompts and evals for forward deployed engineers, developers, architects and principal engineers. One set of files that works in GitHub Copilot and Claude Code.

- **13 agents** that hand work to each other with evidence
- **117 skills** in 8 packs: 84 reused from 14 open-source projects, 33 written here
- **26 prompts** to copy into any model
- **6 judge prompts and 234 eval cases** to check that it all works

[Browse the catalog](docs/catalog.md)

> **Version 0.1.** All eight packs were listed by Claude Code and Copilot CLI in recorded local checks. Model behavior has not been measured. The toolkit adds no paid dependencies or model API calls; its supported checks run locally. See [the eval report](docs/eval-report.md).

## Install

### Any project, no extra tools

Copies the packs you choose into `.github/skills` and `.github/agents` of your project, where Copilot looks for them.

```bash
git clone https://github.com/aditya0703/ai-toolkit.git
python3 ai-toolkit/tools/install.py ~/code/my-app --packs core field-engineering
```

Reload VS Code and open Copilot Chat. Type `/` to see the skills, and pick an agent from the agents dropdown. Add `--tool claude` for Claude Code. Remove everything with `--remove`. Files you edited are kept.

### Claude Code

From the toolkit directory before it is published:

```
/plugin marketplace add .
/plugin install core@ai-toolkit
/plugin install field-engineering@ai-toolkit
```

After publication, replace `.` with the repository URL.

### Copilot CLI

From the toolkit directory before it is published:

```bash
copilot plugin marketplace add .
copilot plugin install core@ai-toolkit
copilot plugin install field-engineering@ai-toolkit
```

After publication, use the repository URL in `copilot plugin marketplace add`.

After publication, Claude Code can use `/plugin marketplace add aditya0703/ai-toolkit`; Copilot CLI can use `copilot plugin marketplace add aditya0703/ai-toolkit`.

## Try it

| Say this | You get |
|---|---|
| "I have a first call with a customer Thursday. They want a chatbot. Help me prepare." | `discovery`: likely causes, questions, the next step to ask for |
| "We start a pilot Monday and nobody wrote down what success means." | `pilot-scorecard`: decision, baseline, floors, stop conditions |
| "What do I check before we build in the customer's cloud?" | `environment-assessment`: blockers sorted by lead time |
| "Build the CSV export end to end with the agent team." | `orchestrate`: spec, design, build, review, docs |
| "What in here should I use?" | `toolkit-guide` |

## Packs

| Pack | For |
|---|---|
| `core` | Agent team, handoffs, task board, concise output, humanizer. Install this first. |
| `field-engineering` | Discovery, environment checks, integration, pilots, rollout, handover |
| `developer` | Specs, plans, TDD, debugging, review, upgrades |
| `architecture` | Design, ADRs, APIs, threat models, diagrams, cost |
| `principal` | RFCs, design review, tech debt, build vs buy, golden paths |
| `ai-engineering` | Prompts, agents, RAG, MCP, evals, guardrails |
| `platform` | CI/CD, infrastructure, SLOs, release, rollback, secrets |
| `cloudflare` | Cloudflare agent setup, Workers delivery, and platform security review |

Install only what you need. Every installed skill takes a little of the model's context.

## How the team works

```mermaid
flowchart LR
  you(["You"]) --> orc["orchestrator"]
  orc --> res["researcher"]
  orc --> fe["field-engineer"]
  orc --> spec["spec-writer"]
  spec --> arch["architect"]
  arch --> impl["implementer"]
  dbg["debugger"] --> impl
  impl --> rev["code-reviewer"]
  rev -->|"changes needed"| impl
  rev --> sec["security-reviewer"]
  sec -->|"changes needed"| impl
  sec --> docs["docs-writer"]
  docs --> orc
```

`test-engineer`, `eval-engineer` and `platform-engineer` join when the work needs them. Each task is one file with acceptance checks. An agent rejects a handoff that has no evidence, and nobody reviews their own work.

## Guides

[Forward deployed engineer](docs/guides/fde.md) | [Developer](docs/guides/developer.md) | [Architect](docs/guides/architect.md) | [Principal engineer](docs/guides/principal.md)

## Local checks

```bash
python3 tools/validate.py
python3 -m unittest discover -s tools/tests
python3 evals/swarm/planted-defects/score.py --prove
```

These checks require no model API or paid service. They verify toolkit files and deterministic fixtures, not AI output quality.

## Keep building

[`prompts/system/toolkit-builder.md`](prompts/system/toolkit-builder.md) is the system prompt behind this repo. Use it to carry on from [the board](work/BOARD.md):

```bash
claude --append-system-prompt-file prompts/system/toolkit-builder.md
```

For Copilot, copy it to `.github/agents/toolkit-builder.agent.md` and pick it from the agents dropdown. Then send: `Continue from work/BOARD.md.`

## Credit

Most of the skills come from other people's work, copied under their licenses with source and commit recorded. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md), [the research ledger](research/sources.yaml) and [links](docs/links.md) to projects worth using directly.

MIT licensed, except files that name another license.
