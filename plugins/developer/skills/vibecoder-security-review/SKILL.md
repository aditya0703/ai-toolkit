---
name: vibecoder-security-review
description: Run a practical OWASP-focused security triage on fast-moving or AI-assisted codebases, especially when you need a quick review for secrets, auth, injection, debug backdoors, uploads, dependencies, and security hygiene.
license: MIT
metadata:
  source: original
---

# Vibecoder Security Review

Use this for an initial, evidence-backed security triage. It is not a formal penetration test, a deep cryptographic audit, or proof that a deployment is safe.

## Workflow

1. Map the stack, entry points, deployment boundary, and tracked files.
2. Run the bundled read-only scanner against the target repository:

   ```bash
   python3 <skill-dir>/scripts/vibecoder_review.py <repo> --format markdown
   ```

3. Inspect every reported location in context. A pattern is a lead, not proof.
4. Trace identity and authorization server-side, follow user-controlled IDs to data access, and verify test/debug paths are disabled in production.
5. Run the package manager's native audit when the lockfile and network are available. Separate dependency advisories from code findings.
6. Report severity, exact location, evidence, impact, smallest safe fix, and verification. Record clean checks and anything that could only be verified at the platform.

## Boundaries

- Do not call environment-injected configuration a leaked secret unless a value is actually committed or shipped to an untrusted client.
- Do not treat documentation, test fixtures, synthetic examples, or platform-managed headers as production vulnerabilities without checking their runtime path.
- Treat client-side checks as UX only; authorization belongs at the server or trusted platform boundary.
- Never print secret values. Redact evidence and recommend rotation when a real secret is found.
- For LLM features, check separation of untrusted content from system instructions and validate model output before SQL, shell, code, templates, or privileged tools.

The scanner is deliberately conservative and repository-agnostic. Use `cloudflare-security-review` as well when the target is a Cloudflare Worker or edge deployment.
