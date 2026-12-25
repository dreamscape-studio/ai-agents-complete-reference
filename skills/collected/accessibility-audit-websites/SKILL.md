---
name: accessibility-audit-websites
description: "Audit semantic and keyboard accessibility so polished visuals do not hide broken interaction."
license: MIT
---

# Accessibility Audit Websites

- Source: TheGoat395/Agent-Skills (skills/accessibility-audit-websites)
- Author: TheGoat395 and contributors
- Licence: MIT
- Source URL: https://github.com/TheGoat395/Agent-Skills/blob/HEAD/skills/accessibility-audit-websites/SKILL.md
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references, templates, or scripts (not copied here).

## When to use

Checking a website/app surface for accessibility before claiming it is ready.

## Inputs

Target URL/surface, project scripts, and available inspection tooling (browser, keyboard, screen reader if available).

## Steps

1. Inspect the affected surface and reuse existing project context and tooling.
2. Sample the real keyboard journeys, accessible names and states, form errors, focus visibility, and media alternatives — including open, invalid, and loading states where they change accessibility.
3. An automated scan alone is insufficient; pair it with manual keyboard checks.
4. Fix issues in scope; otherwise record exact evidence and remaining risk.
5. Summarize commands, URLs, screenshots/checks, changed files, and what was not tested.

## Outputs

Audited surfaces with manual-check evidence, sampled coverage, and unassessed areas named.

## Limits and pitfalls

Sampled success does not establish whole-site WCAG conformance.
