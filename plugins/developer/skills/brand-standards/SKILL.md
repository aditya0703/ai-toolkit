---
name: brand-standards
description: Apply a product or organization’s brand standards consistently to interfaces, documents, presentations, and other user-facing artifacts. Use when a brand guide, design system, content standard, logo rule, typography rule, color palette, or tone of voice must shape new work or a review. If no standards exist, identify the gap and propose a small provisional system instead of presenting guesses as approved brand rules.
license: MIT
metadata:
  source: original
---

# Brand standards

Make the artifact feel like it belongs to the same organization everywhere it appears. Brand is not decoration: it includes visual identity, language, accessibility, and the decisions that keep those things consistent.

## 1. Find the source of truth

Before editing, look for the project's brand or design guidance in the repository and the files the user supplied. Check likely locations such as `brand`, `design`, `docs`, `assets`, `public`, `src`, and `README` files. Inspect existing artifacts for conventions that are clearly established, but label inferred conventions as inferred.

Separate:

- **Required:** explicitly documented rules or direct user instructions
- **Existing:** repeated patterns that should be preserved unless they conflict with a rule
- **Inferred:** observed patterns with no authoritative source
- **Proposed:** useful defaults that still need approval
- **Unknown:** missing information that could materially change the result

When sources conflict, use this order unless the user gives a different one: direct user or legal requirement, versioned brand or design-system rule, approved token/component implementation, product-specific documented rule, repeated existing pattern, then proposed default. Report the conflict and decision owner; do not silently average values.

Do not invent a logo, trademark treatment, font license, color meaning, or accessibility exception and call it official. If a missing decision blocks faithful work, ask a focused question. If it does not block a draft, proceed with a clearly labeled proposal.

## 2. Build a compact brand contract

Write down only the rules relevant to this artifact:

| Area | Rule | Source | Status |
|---|---|---|---|
| Voice | Plain, direct, warm | brand/voice.md | required |
| Color | Primary blue and approved neutrals | design/tokens.json | required |
| Type | Approved display and body families | brand/typography.md | required |
| Layout | Spacing and container conventions | existing product | existing |
| Unknown | Dark-mode logo treatment | not found | unknown |

Include values, not adjectives. “Use the brand blue” is not a usable rule until the source defines the color or the user approves a value. Record an owner, version or effective date, and deprecation/migration note when the rule is a shared token or component contract.

Keep semantic meaning separate from channel representation. `text.muted` may map to different concrete values in web, email, print, or presentation output, but its meaning and accessibility intent must remain stable. Check primitive, semantic, and component tokens before adding a one-off value.

## 3. Apply it by artifact

For interfaces, check:

- type family, weight, size, line height, and hierarchy
- color tokens, contrast, focus states, disabled states, and semantic meaning
- spacing, grid, containers, radii, borders, shadows, and responsive behavior
- logo or mark clear space, aspect ratio, and light/dark treatment
- component states, empty/error/success messages, and interaction tone
- accessible names, keyboard focus, reduced motion, and readable zoom behavior
- light/dark themes, responsive breakpoints, print or export, and localization expansion when in scope

For documents and presentations, check:

- title and body hierarchy, page or slide rhythm, margins, and alignment
- approved colors and type, including legibility in print or projection
- voice, terminology, capitalization, numerals, and calls to action
- image, icon, chart, and logo treatment, including attribution or licensing where relevant
- exported/rendered output, projection or print legibility, and chart sources, units, dates, and uncertainty

For copy, check:

- who is speaking and who is being addressed
- tone in normal, error, urgent, and sensitive situations
- jargon, promises, claims, and terms that should remain consistent
- whether a shorter or clearer sentence preserves the intended meaning
- approved product names, terminology, claims, caveats, and audience-specific tone

For diagrams, preserve the diagram's factual evidence and use color, icons, and line styles consistently. Do not make color the only carrier of status, ownership, severity, or trust boundary.

For assets, verify the actual source file, variant, aspect ratio, clear space, light/dark treatment, and license or attribution where relevant. Do not redraw or fabricate a logo when the source is missing.

## 4. Handle common situations

Apply the relevant checks when you encounter:

- token drift between pages, themes, exports, or channels;
- typography fallback, missing weights, or font-loading failures;
- inconsistent loading, empty, error, disabled, focus, or success states;
- a rebrand or token migration where old and new systems overlap;
- localization, regional content, or audience-specific adaptations;
- a source guide and existing implementation that disagree;
- a requested exception to the standard;
- a public artifact with claims, customer marks, legal language, or internal-only details.

Preserve commands, API names, URLs, identifiers, quoted text, uncertainty, legal meaning, and factual caveats. Brand treatment must not turn an estimate into a promise or remove a warning to make the artifact friendlier.

## 5. Verify, then report exceptions

Use the project's available checks: tests, lint, screenshots, visual review, accessibility checks, document rendering, or a comparison against the source-of-truth files. Do not claim pixel or brand compliance from source inspection alone when rendered output matters.

Distinguish source inspection from rendered verification. If appearance, layout, font loading, contrast, print, projection, export, or interaction is part of the claim, inspect the rendered artifact at the delivery size or state. If that evidence is unavailable, say so and do not give unconditional sign-off.

Report:

```text
Artifact and audience: <what was reviewed or changed>
Scope and variants: <channels, themes, states, locales, or formats inspected>
Applied: <required rules and existing conventions, with sources>
Inferred: <patterns observed but not approved>
Proposed: <new defaults that need approval, if any>
Findings: <location, expected rule, observed result, severity, and evidence>
Exceptions: <rule, location, reason, risk, owner, and review date>
Verification: <checks run, rendered evidence, and what each proved>
Open questions: <only decisions that remain material>
```

When a conflict appears, preserve accessibility, legal, and factual requirements and call out the brand trade-off. Automate detection and reporting where useful, but require approval for new brand rules, broad token migrations, trademark treatment, and exceptions. Never hide an exception just to make the artifact look consistent, and never print secret values or private brand-file contents in the report.
