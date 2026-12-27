# Toolkit blueprint

## Implementation status

The original build plan is complete as a local v0.1.0 repository. It contains eight installable packs, 117 skills, 13 agents, 26 copy-ready prompts, six judging rubrics and 234 behavior case fixtures. The work board records local build and compatibility evidence.

The project is free to clone and inspect. It adds no paid dependencies, provider API configuration, model-call evals or usage budget. Model behavior is explicitly unmeasured.

## Pack inventory

| Pack | Skills | Main jobs |
|---|---:|---|
| `core` | 8 | Routing, orchestration, handoffs, task tracking, concise output and verification |
| `developer` | 37 | Codebase orientation, specs, frontend design, UI research, animations, native UI, shaders, debugging, testing, reviews and upgrades |
| `field-engineering` | 20 | Discovery, environment checks, integration, pilots, rollout and handover |
| `architecture` | 11 | System design, APIs, threat models, diagrams, migration and capacity |
| `principal` | 7 | RFCs, design reviews, technical debt, build vs buy, incidents and golden paths |
| `ai-engineering` | 21 | Prompts, agents, RAG, MCP, eval design, observability and guardrails |
| `platform` | 10 | CI/CD, infrastructure, observability, release, rollback and secrets |
| `cloudflare` | 3 | Cloudflare agent setup, Workers delivery and platform security review |

The core pack contains the 13 role agents. Counts and job mapping are generated in [the catalog](catalog.md) and [the gap map](../research/gap-map.md).

## Portability

Use the supported legacy plugin manifests and common skill layout for Claude Code and Copilot CLI. Skill metadata follows the [Agent Skills specification](https://agentskills.io/specification). Keep agent frontmatter to the supported shared fields and describe tool limits in role instructions. Agent tool lists are not treated as a cross-tool security boundary.

The local install script copies selected packs into a project's `.github/skills` and `.github/agents`, or `.claude/skills` and `.claude/agents`. The recorded CLI check listed all eight packs in Claude Code 2.1.358 and Copilot CLI 1.0.129. Copilot behavior in the VS Code UI is not verified.

See [Copilot CLI plugin docs](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference), [Copilot custom agent docs](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/create-custom-agents-for-cli), and [Claude subagent docs](https://code.claude.com/docs/en/sub-agents).

## Source and license decisions

The repository reuses 84 skills from 14 public projects and includes 33 original skills. [The source ledger](../research/sources.yaml) pins commits and records reviewed files; [third-party notices](../THIRD_PARTY_NOTICES.md) retain required license text and explain adaptations. MIT, Apache-2.0, and CC-BY-4.0 work retains attribution and license notices. Share-alike and unlicensed material is linked or excluded.

## Free local verification

Supported checks use local Python and repository files:

- `python3 tools/validate.py` checks metadata, links, licenses, sources, secrets and generated files.
- `python3 -m unittest discover -s tools/tests` checks the local tooling.
- `python3 evals/swarm/planted-defects/score.py --prove` checks the deterministic sample-app fixture.

Trigger, quiet and outcome cases are stored with each pack. Generating those files does not run them against a model. No paid service, provider API, or hosted eval runtime is part of this toolkit. See [the eval report](eval-report.md) for what has and has not been measured.

## Release boundary

The local v0.1.0 docs and install path are prepared. Pushing, tagging, opening a PR or publishing a marketplace listing is a separate external action and has not been done.
