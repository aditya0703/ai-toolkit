# Guide: senior architect

Install `core` and `architecture`. Add `ai-engineering` for AI systems.

| You want to | Say something like | Skill |
|---|---|---|
| Design a system | "Notification service for 5 million users." | `system-design` |
| Write a short proposal | "Move file storage to object storage, two pages." | `design-doc` |
| Record a decision | "We chose Postgres over Kafka. Record why." | `adr` |
| Define a contract | "Endpoints and errors for billing before frontend starts." | `api-and-interface-design` |
| Find the threats | "Customers upload documents and an agent acts on them." | `threat-model` |
| Draw it | "A picture of these services for the README." | `c4-diagram` |
| Draw it with cloud icons | "Our AWS setup for a customer slide." | `arch-diagram` |
| Check cost and scale | "Traffic grows five times. What breaks first?" | `cost-and-capacity` |
| Pick a pattern | "One slow supplier drags everything down." | `cloud-design-patterns` |
| Retire something | "40 clients still call v1." | `deprecation-and-migration` |
| Settle the terms | "Account means two things here." | `domain-modeling` |

**A good order for a new system:** `system-design`, `threat-model`, `cost-and-capacity`, then `adr` for each choice that is hard to undo. Ask someone else to run `design-review` from the principal pack.
