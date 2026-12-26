# Environment worksheet: <customer> / <system>

Checked by: <name> on <date>. Status is **seen**, **told by <who>** or **unknown**.

## Request path

`<user> -> <entry point> -> <our service> -> <their system> -> <data store>`

| Hop | Host and port | Auth | Tested from | Result | Date |
|---|---|---|---|---|---|

## Runtime
- Platform and version:
- Who can deploy, and how:
- Package and image sources allowed:
- CPU, memory, GPU and disk limits:

## Network
- Outbound rules and proxy:
- TLS inspection, and the root certificate to trust:
- DNS (public, private, split):
- How an allowlist change is requested, and how long it takes:

## Identity
- User sign-in:
- Service identity and its scopes:
- Token lifetime and rotation:
- Approver:

## Data
| Dataset | System of record | Owner | Volume | Freshness | Personal data | Region |
|---|---|---|---|---|---|---|

- Test data available, and how it differs from production:

## AI use
- Approved models, vendors and regions:
- Data classes allowed in prompts:
- Retention and training terms:
- Who signs off:

## Change control
- Freeze windows:
- Approval steps and evidence:
- Environments, and what differs between them:

## Operations
- On-call after go-live:
- Logs, metrics and alerts go to:
- Support hours and escalation:
