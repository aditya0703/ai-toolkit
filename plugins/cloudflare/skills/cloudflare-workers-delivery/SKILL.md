---
name: cloudflare-workers-delivery
description: Plan, implement, and verify a Cloudflare Workers change. Use when building or reviewing a Worker, Pages Function, Durable Object, D1, R2, KV, Queue, Hyperdrive, or Wrangler deployment and when the request needs Cloudflare-specific bindings, local development, migrations, rollout, or rollback.
license: MIT
metadata:
  source: original
---

# Cloudflare Workers delivery

Treat `wrangler.toml` or `wrangler.jsonc` as the project contract. Read it before changing code, and use the current Cloudflare documentation when a product behavior or CLI flag is uncertain.

## 1. Map the deployment

Identify:

- Worker entrypoint, compatibility date, build command, and environments
- Bindings: `env`, D1, KV, R2, Queues, Durable Objects, service bindings, and secrets
- Routes, custom domains, Pages projects, and which environment is production
- Migrations and whether a deployment can be rolled back without losing data

Never invent a binding name. Follow the existing config and source references.

## 2. Make the smallest safe change

- Keep request and response behavior explicit at the Worker boundary.
- Validate untrusted input before using it in SQL, object keys, cache keys, redirects, or outbound URLs.
- Keep secrets in Wrangler secrets or the configured secret store, never in `vars`, source, logs, or examples.
- Use platform APIs and bindings through the supported runtime interfaces; do not assume Node APIs are available.
- Keep migrations backward compatible when old and new code may overlap.

## 3. Verify locally

Run the repository's checks first, then the narrowest relevant Worker checks. Use `wrangler dev` for an isolated local smoke test when the project supports it. Test:

- happy path and malformed input
- binding unavailable or permission denied
- timeout and upstream failure
- cache behavior, if present
- migration from the previous schema
- authentication and authorization boundaries

Do not use production credentials in local development.

## 4. Deploy deliberately

Before `wrangler deploy`, state the target environment, the change, the migration order, the expected user-visible signal, and the rollback path. Prefer a preview or non-production environment first. After deployment, verify from the user-facing route and inspect logs or metrics; a successful CLI command alone is not proof that the service works.

For a destructive migration or irreversible data change, stop and get explicit approval. Use the `rollback` skill for the recovery plan.
