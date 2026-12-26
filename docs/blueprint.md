# Repository Blueprint

## Phase 0: orientation

- License: MIT
- Visibility: public
- Target tools: Claude Code and GitHub Copilot CLI
- Priority user: forward deployed engineer
- Repository: initial README and builder prompt existed; both are preserved
- Available local tools: Git 2.39.3, Python 3.12.10, Node 20.11.1
- Missing local CLIs: `claude`, `copilot`
- Current Git object format: SHA-256
- Research reviewed: 2026-12-26; details in [`research/sources.yaml`](../research/sources.yaml)
- Job coverage: [`research/gap-map.md`](../research/gap-map.md)

## v1 design

Build a small, searchable collection of seven installable packs. Skills are the primary cross-tool unit. Each pack also includes a small set of role agents where their instructions add value beyond the skill catalog. Copy only source material with an explicit permissive license and preserve its notice. Write original material for the FDE and principal-engineer workflows, which are not covered end to end by a reusable source.

Use the supported legacy plugin layout for the shared CLI path: `.claude-plugin/marketplace.json`, a `.claude-plugin/plugin.json` per pack, and `skills/` directories containing standard `SKILL.md` files. Current Copilot docs say the CLI supports legacy plugin manifests in `.claude-plugin/plugin.json` and discovers the marketplace catalog from `.claude-plugin/marketplace.json`. Current Agent Plugins 1.0 does not define portable agents, so v1 will not use its root `plugin.json` schema. See the [Copilot plugin reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference), [shared plugin reference](https://docs.github.com/en/copilot/reference/plugin-and-marketplace-reference), and [Claude plugin manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference).

Use the Agent Skills standard's portable `name`, `description`, `license`, `compatibility`, `metadata`, and `allowed-tools` fields. Keep `allowed-tools` narrow, but never present it as a security boundary: Copilot CLI permissions can allow tools even when they are absent from a skill. Shared agents will use `.agent.md` files with `name`, `description`, and `tools`; keep least-privilege behavior in the role contract and verify it against both CLIs before claiming tool parity. The local CLIs are absent in this environment, so real listing and install checks are currently blocked. See the [Agent Skills specification](https://agentskills.io/specification), [Copilot skill docs](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills), [Copilot agent docs](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/create-custom-agents-for-cli), and [Claude subagent docs](https://code.claude.com/docs/en/sub-agents).

### Packs and planned assets

| Pack | Skills | Reuse decision |
|---|---|---|
| `core` | orchestrate, handoff, track-work, concise-output, humanizer, toolkit-guide | Adapt Superpowers/Matt Pocock handoff ideas and the MIT humanizer; original board/catalog router |
| `developer` | spec, plan, tdd, debug, refactor, code-review, pr-description, dependency-upgrade | Adapt Superpowers and Matt Pocock; adapt Addy Osmani ADR/eval structure where relevant |
| `field-engineering` | discovery, environment-assessment, integration-plan, pilot-scorecard, demo-script, go-live-runbook, field-feedback | Original workflows; catalog GOV.UK, cloud migration, pilot, and SRE references |
| `architecture` | system-design, adr, api-contract, threat-model, migration-plan, c4-diagram, cost-and-capacity | Original workflows with links to C4, OpenAPI, OWASP, AWS, and FinOps references |
| `principal` | rfc, design-review, tech-debt-portfolio, build-vs-buy, incident-review, golden-path | Original workflows with links to Google SRE, Thoughtworks, CNCF, Backstage, and Fowler |
| `ai-engineering` | prompt-design, agent-design, tool-and-mcp-design, rag-design, eval-design, llm-observability, guardrails, cost-and-latency | Original workflows; link to licensed MCP material and promptfoo; adapt Addy's eval case structure |
| `platform` | ci-cd, infrastructure-review, observability, release, rollback, secrets-and-access | Adapt GitHub's MIT GitHub Actions hardening workflow; original remaining skills |

The full job-to-asset mapping and source decisions are in [`research/gap-map.md`](../research/gap-map.md). Long-tail external collections remain catalog links; v1 does not copy from the CC-BY-SA Trail of Bits collection or unlicensed Anthropic skill folders.

### Foundation and task flow

1. Create `AGENTS.md` (canonical repo rules), one-line `CLAUDE.md`, marketplace and plugin manifests, `core` pack, local validators, board/catalog generators, CI, and a small `evals/fixtures/sample-app`.
2. Run one feature through the full handoff chain. The sample app will contain a pagination boundary bug and a cross-tenant invoice access flaw. Code and security reviewers must identify both with evidence. Use the results to refine task and review contracts.
3. Build packs in this order: developer, field-engineering, architecture, principal, ai-engineering, platform. Finish each pack's static and behavior evals before moving on.
4. Add static validation for skill/agent metadata, links, source notices, task dependencies and paths, generated files, and secret-like strings. Add at least three trigger cases, two non-trigger cases, and one outcome case per skill.
5. Run model-based comparisons only after the user approves the cost. Use isolated with/without runs, report failures and variance, and store the results in `docs/eval-report.md`. Use deterministic graders wherever possible.
6. Finish user guides, generated catalog, security/contributing docs, changelog, and `v0.1.0` release notes. Stop before any push or publication.

### Source and license decisions

- Adapt selected MIT assets from `obra/superpowers`, `addyosmani/agent-skills`, `mattpocock/skills`, `github/awesome-copilot`, and `blader/humanizer`. Each resulting skill will name its source commit in metadata, and `THIRD_PARTY_NOTICES.md` will name the source, license, and changes. Keep required MIT text in the repository.
- Do not copy from `anthropics/skills` `doc-coauthoring` (no license file), or from `trailofbits/skills` (CC-BY-SA-4.0). Keep them as catalog references.
- Keep the licensed Anthropic `mcp-builder` folder and promptfoo as links. The toolkit will not bundle a test/eval runtime or MCP server.
- Do not add automatic hooks or install external MCP servers in v1.

### Eval and compatibility plan

- Tier 1: Python/Node static validation in CI, no model calls.
- Tier 2: behavior cases for each core skill and pack; use `claude plugin eval` when Claude CLI is available and promptfoo for optional Copilot or cross-model comparisons.
- Tier 3: end-to-end fixture handoffs in Phase 4, including the planted functional and security defects.
- Tier 4: adversarial fixtures for prompt injection in files, secret leakage, untrusted shell input, and unsafe tool suggestions.
- Real plugin installation/listing in both CLIs remains a required validation task; it cannot be completed until those CLIs are available. No result is claimed before it is observed.

### Task graph

`T-0001 orient` → `T-0002 research` → `T-0003 blueprint approval` → foundation/core → one end-to-end sample-app slice → developer → field-engineering → architecture → principal → ai-engineering → platform → full eval/hardening → guides/catalog/release notes.

Each task file will name its paths and acceptance checks. The generated board will show dependency-ready work and block downstream packs until their predecessor gates pass. Local commits are one per completed task after work moves to a feature branch; pre-existing README and prompt changes remain untouched.

### Out of scope for v1

- Installing or running MCP servers, autonomous hooks, or other tools with side effects.
- Copying share-alike or unlicensed skills into this MIT repository.
- Bundling a prompt/eval framework or making paid model calls part of the quickstart.
- Publishing a marketplace, tagging a release, pushing a branch, or opening a PR without a later explicit go-ahead.

## Approval gate

This document is the Phase 2 blueprint. Foundation work starts after explicit approval.
