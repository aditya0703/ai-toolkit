---
name: secrets-and-access
description: Use when an app, pipeline or agent needs credentials, when designing service access or rotation, or when a secret has leaked into code, logs, chat or a prompt. Covers storage, least privilege, short-lived credentials and leak response.
license: MIT
metadata:
  source: original
---

# Secrets and access

The best secret is the one you do not have. The next best is one that expires today.

## A secret has leaked

Do these in order. Speed matters more than tidiness.

1. **Revoke or rotate it.** Deleting the commit does not help, because copies exist already.
2. **Check whether it was used:** provider logs, from the time it leaked.
3. **Find what it could reach** and check there too.
4. **Tell the security contact.** Customer or personal data may start a legal clock.
5. Then clean the history, logs and caches.
6. Close the hole: scanning before commit and in CI, and a better way to get the credential.

Never repeat the secret in a ticket, a message or a prompt. Name its location and type.

## Choosing how to authenticate

Take the first that works:

1. **Workload identity.** The platform vouches for the service. Nothing to store.
2. **Federated tokens** for CI, such as OIDC from GitHub Actions to a cloud role.
3. **Short-lived credentials** issued by a secret manager.
4. **A stored secret** with an owner, an expiry date and automatic rotation.

A person's own credentials never go into a service, a pipeline or an agent.

## Storing

- One secret manager. The app reads from it at start or on demand.
- Not in code, images, client bundles, tickets, wikis, prompts or shell history.
- Commit a `.env.example` with names only. Ignore the real file.
- Separate values per environment. Production is not readable from development.

## Least access

- One identity per service and environment
- Name the actions and resources. Remove wildcards.
- Start with nothing and add what the logs show is denied
- Time-limited elevation for people, with an audit trail
- Review unused access every quarter

## For AI agents

- The agent calls a tool. The tool holds the credential. The model never sees it.
- Use the requesting user's rights, not one shared powerful account.
- Read-only by default. Separate identity for anything that writes.
- Keep secrets out of traces, tool results and error messages.

## Rotation

Support two valid values at once: add the new one, move the users, remove the old one. If rotating needs downtime, fix that first, because you will have to do it on a bad day.

## Check

- [ ] Every secret has an owner, a place and an expiry
- [ ] Scanning runs before commit and in CI
- [ ] Rotation has been done once, on purpose
- [ ] You can say who used a credential, and when
- [ ] Someone who leaves loses access the same day
