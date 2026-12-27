---
name: cloudflare-security-review
description: Review Cloudflare Workers and edge configuration for security issues. Use when auditing a Worker, Wrangler config, Cloudflare binding, edge route, API endpoint, cache rule, R2 object access, D1 query, Durable Object, or deployment workflow for exposure, privilege, secret leakage, or request-boundary mistakes.
license: MIT
metadata:
  source: original
---

# Cloudflare security review

Start by naming the environment and trust boundaries: internet request, Cloudflare edge, Worker, bindings, upstream services, and deployment identity. Review the code and the effective Wrangler configuration together.

## Check these boundaries

- Authentication and authorization are enforced server-side for every sensitive route.
- Tenant, account, and object identifiers come from an authorized identity, not only from the URL or request body.
- CORS, redirects, origin checks, and webhook signatures are explicit and narrow.
- SQL uses parameterized queries; object keys and cache keys cannot escape their intended namespace.
- Cache responses do not mix users or tenants and do not cache private data accidentally.
- R2, KV, D1, Queues, Durable Objects, and service bindings have the minimum needed access.
- Secrets are not in source, `vars`, client responses, logs, deployment output, or fixtures.
- Outbound fetches validate destinations and do not become an SSRF path.
- Rate limits, body-size limits, timeouts, and abuse controls exist where the route needs them.
- Production routes and deployment credentials are separated from preview or development environments.

## Report

For each finding, give:

```text
Severity: critical | high | medium | low
Location: file:line or binding/route
Boundary: what crosses the trust boundary
Evidence: the exact behavior that makes it risky
Impact: what an attacker or accidental caller can do
Fix: the smallest safe change
Verification: the test or observation that proves the fix
```

Do not call a configuration safe merely because the Worker deployed. Say when you could inspect only source, only config, or only a deployment result. Never print secret values.
