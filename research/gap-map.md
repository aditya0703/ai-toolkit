# Research gap map

Each listed user job has a route through the installed toolkit. `adapt` identifies a licensed upstream skill already in the pack; `write` identifies original toolkit work; `link` points to an external reference. The full inventory of all 117 skills is generated in [`docs/catalog.md`](../docs/catalog.md).

| User | Job | Decision | Toolkit path | Useful reference |
|---|---|---|---|---|
| Developer | Ship a feature | adapt | `spec-driven-development`, `writing-plans`, `incremental-implementation`, `acquire-codebase-knowledge` | `obra/superpowers`, `mattpocock/skills`, `addyosmani/agent-skills` |
| Developer | Fix a bug | adapt | `systematic-debugging`, `test-gap-audit`, `test-driven-development` | `obra/superpowers`, `github/awesome-copilot` |
| Developer | Refactor safely | adapt | `code-simplification`, `test-driven-development`, `performance-optimization` | `addyosmani/agent-skills`, `obra/superpowers` |
| Developer | Review a PR | adapt | `code-review-and-quality`, `security-and-hardening`, `receiving-code-review`; `code-reviewer` and `security-reviewer` agents | `addyosmani/agent-skills`, `obra/superpowers` |
| Developer | Write tests | adapt | `test-driven-development`, `test-gap-audit`, `writing-plans` | `obra/superpowers`, `github/awesome-copilot` |
| Developer | Upgrade dependencies | write | `dependency-upgrade` | package manager and upstream security advisory docs |
| Developer | Describe a PR | write | `pr-description` | repo contribution guide and issue context |
| Developer | Understand an unfamiliar codebase | adapt | `acquire-codebase-knowledge` | `github/awesome-copilot` |
| FDE | Customer discovery | adapt | `discovery`, `to-questionnaire`, `scope-engagement` | [GOV.UK discovery](https://www.gov.uk/service-manual/agile-delivery/how-the-discovery-phase-works) and [discovery research](https://www.gov.uk/service-manual/user-research/user-research-in-discovery) |
| FDE | Environment assessment | write/adapt | `environment-assessment`, `connectivity-triage`, `regulated-readiness`, `estimate` | [Azure workload assessment](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/migrate/assess) |
| FDE | Plan an integration | adapt | `enterprise-integration`, `task-spec`, `work-breakdown` | [OpenAPI](https://swagger.io/specification/) and [OWASP MCP security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) |
| FDE | Pilot with a scorecard | write/adapt | `pilot-scorecard`, `value-case`, `estimate` | [AWS proof-of-concept guidance](https://docs.aws.amazon.com/prescriptive-guidance/latest/opensearch-service-migration/stage-2-poc.html) |
| FDE | Prepare a demo | adapt | `demo-prep` | Source's wider FDE command and record model stays link-only; the copied skill works on supplied context |
| FDE | Go live | adapt | `rollout-runbook`, `shipping-and-launch`, `handover`, `status-report` | [Azure migration preparation](https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/migrate/prepare-workloads-cloud) and [Google SRE canarying](https://sre.google/workbook/canarying-releases/) |
| FDE | Feed findings back to product | adapt | `field-productization`, `readout`, `adoption-and-scale` | `anotb/forward-deployed` |
| Senior architect | System design | write/adapt | `system-design`, `domain-modeling`, `design-doc`, `cloud-design-patterns` | [AWS Well-Architected](https://docs.aws.amazon.com/wellarchitected/latest/framework/framework.html) |
| Senior architect | Record an ADR | write | `adr` and its template | [ADR home](https://adr.github.io/) |
| Senior architect | Define an API contract | adapt | `api-and-interface-design` | [OpenAPI Specification](https://swagger.io/specification/) |
| Senior architect | Threat model | write/adapt | `threat-model`, `security-and-hardening`, `mcp-security-audit` | [OWASP threat modeling](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html) and [MCP security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) |
| Senior architect | Plan a migration | adapt | `deprecation-and-migration`, `system-design` | `addyosmani/agent-skills` |
| Senior architect | Draw architecture | write/adapt | `c4-diagram`, `arch-diagram` | [C4 model](https://c4model.com/introduction) |
| Senior architect | Cost and capacity | write | `cost-and-capacity` | [FinOps unit economics](https://framework.finops.org/framework/capabilities/unit-economics/) |
| Principal engineer | Write an RFC | write | `rfc` | `docs/guides/principal.md` |
| Principal engineer | Review cross-team design | write | `design-review` and the `architect` agent | `docs/guides/architect.md` |
| Principal engineer | Manage technical debt | write | `tech-debt-portfolio`, `doubt-driven-development` | [Martin Fowler's debt quadrant](https://martinfowler.com/bliki/TechnicalDebtQuadrant.html) |
| Principal engineer | Build versus buy | write | `build-vs-buy` | [Thoughtworks build/buy framework](https://www.thoughtworks.com/content/dam/thoughtworks/documents/e-book/tw_ebook_build_vs_buy.pdf) |
| Principal engineer | Learn from incidents | write/adapt | `incident-postmortem`, `agent-incident-review` | [Google SRE postmortem practices](https://sre.google/workbook/postmortem-culture/) |
| Principal engineer | Establish a golden path | write | `golden-path` | [CNCF platform maturity](https://tag-app-delivery.cncf.io/whitepapers/platform-eng-maturity-model/) and [Backstage templates](https://backstage.io/docs/features/software-templates/) |
| AI engineer | Design prompts | write | `prompt-design` and `prompts/ai/` | `docs/catalog.md` |
| AI engineer | Design agents | write/adapt | `agent-design`, `agent-instructions`, `context-engineering`, `unattended-readiness` | [Agent Skills spec](https://agentskills.io/specification) |
| AI engineer | Design tools and MCP | adapt | `mcp-builder`, `mcp-security-audit`, `enterprise-integration` | [Anthropic MCP Builder](https://github.com/anthropics/skills/tree/main/skills/mcp-builder) and [OWASP MCP security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) |
| AI engineer | Design RAG | write/adapt | `rag-design`, `evaluate-rag`, `error-discovery` | [AI Evals Course skills](https://github.com/ai-evals-course/evals-skills) |
| AI engineer | Design evaluations | adapt | `eval-harness`, `eval-audit`, `validate-evaluator`, `write-code-eval`, `write-judge-prompt` | Offline fixture checks only; model behavior is unmeasured |
| AI engineer | Observe LLM systems | write/adapt | `llm-observability`, `build-review-interface`, `error-discovery` | `wshobson/agents` |
| AI engineer | Add guardrails | write/adapt | `guardrails`, `mcp-security-audit`, `security-and-hardening` | [OWASP MCP security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) and Trail of Bits (link-only) |
| AI engineer | Manage cost and latency | write | `llm-cost-and-latency` | [FinOps unit economics](https://framework.finops.org/framework/capabilities/unit-economics/) |
| Platform engineer | Build secure CI/CD | adapt | `github-actions-hardening`, `ci-cd-and-automation` | `github/awesome-copilot`, `addyosmani/agent-skills` |
| Platform engineer | Review infrastructure | write | `infrastructure-review` | cloud provider architecture docs |
| Platform engineer | Set observability and SLOs | adapt | `observability-and-instrumentation`, `slo-implementation` | `addyosmani/agent-skills`, `wshobson/agents` |
| Platform engineer | Ship a release | adapt | `shipping-and-launch` | [Google SRE canarying](https://sre.google/workbook/canarying-releases/) |
| Platform engineer | Roll back safely | write | `rollback`, `incident-runbook-templates` | `docs/guides/principal.md` |
| Platform engineer | Manage secrets and access | write | `secrets-and-access`, `security-and-hardening` | [OWASP MCP security](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html) |

## Licensing and reuse

- 84 skills are attributed to 14 pinned source projects; 33 are original. Source, commit, license, changes, and destination paths are recorded in [`research/sources.yaml`](sources.yaml), with full license text in [`licenses/`](../licenses/) and a generated summary in [`THIRD_PARTY_NOTICES.md`](../THIRD_PARTY_NOTICES.md).
- Copied material is MIT, Apache-2.0, or CC-BY-4.0. Attribution and license notices are retained. Share-alike CC-BY-SA material and unlicensed work remain link-only unless their reuse terms can be preserved explicitly.
- The marketplace, copied skills, generated evaluation cases, local script tests, and real CLI install checks are separate evidence. Model quality and planted-defect reviewer outcomes still await the gated model evals.
