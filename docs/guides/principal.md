# Guide: principal engineer

Install `core` and `principal`. Add `architecture` for design work.

| You want to | Say something like | Skill |
|---|---|---|
| Get teams to agree | "Every backend team should use one event format." | `rfc` |
| Review another team's design | "Tell me what's wrong with this before they build it." | `design-review` |
| Decide what debt to pay | "60 items, one engineer, one quarter." | `tech-debt-portfolio` |
| Choose build or buy | "Our own feature flags or a vendor?" | `build-vs-buy` |
| Learn from an outage | "Payments were down 47 minutes." | `incident-postmortem` |
| Learn from an AI failure | "The agent refunded 80 customers it shouldn't have." | `agent-incident-review` |
| Set a standard people use | "Eleven teams deploy eleven ways." | `golden-path` |
| Attack your own plan | "I'm about to run an irreversible migration. Prove me wrong." | `doubt-driven-development` |

`agent-incident-review` is in the `ai-engineering` pack.

**Before a big decision:** run the [pre-mortem prompt](../../prompts/principal/pre-mortem.md), then `doubt-driven-development` on the part that cannot be undone.
