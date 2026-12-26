---
name: infrastructure-review
description: Use when reviewing Terraform, Bicep, CloudFormation, Pulumi, Kubernetes manifests, Helm charts or Dockerfiles, reading a plan output, or before applying infrastructure changes. Finds destructive changes, exposure and cost surprises. Read-only.
license: MIT
metadata:
  source: original
---

# Infrastructure review

Read the plan, not only the code. The code says what someone meant. The plan says what will happen.

## Rules

- Never run apply, destroy, delete or a state command. Produce or read a plan.
- Do not print secret values. State files often contain them.
- Say which environment this is before anything else.

## 1. What will be destroyed or replaced?

Search the plan for destroy, replace and forced replacement. For each one that holds data or an address: is it backed up, has a restore been tested, who depends on the name or IP? A renamed resource is often a delete plus a create. Unexpected replacement blocks the change.

## 2. Who can reach it?

- Public addresses, open security groups, public buckets, `0.0.0.0/0`
- Wildcards in access policies, and roles that can grant themselves more
- Containers running as root, privileged, or with host mounts
- Secrets in variables, plain environment values, images or outputs. See `secrets-and-access`.
- Encryption at rest and in transit, and who holds the keys

## 3. What happens when it fails?

- More than one zone where it matters, and replicas really spread out
- Health checks that test the service and not just the port
- Resource requests and limits, disruption budgets, autoscaling bounds
- Backups with a tested restore, and deletion protection on stores
- Timeouts and quotas

## 4. What will it cost?

New always-on resources, large sizes, cross-zone and outbound traffic, log retention, and things created per tenant or per branch. Estimate the monthly change.

## 5. Can someone maintain it?

Pinned provider, module and image versions. Remote state with locking. Names, tags and an owner. No copy of a module that already exists. No manual step that lives in someone's head.

## 6. Can it be undone?

Which step is the point of no return? Does the order work if it stops halfway? See `rollback`.

## Report

```
Environment:            Plan: +<add> ~<change> -<destroy>
Verdict: safe | safe with changes | do not apply

Blocks: <resource, file:line, what happens, fix>
Fix soon:
Cost: about <+/- per month>, because <what>
Point of no return: <step, or none>
Checked against: <plan output | code only>
```

If you had only the code and no plan, say so. That lowers how much this review is worth.
