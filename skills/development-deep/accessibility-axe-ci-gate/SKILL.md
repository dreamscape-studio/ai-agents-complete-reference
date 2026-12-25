---
name: accessibility-axe-ci-gate
description: "Use when: Accessibility regressions ship unnoticed."
license: MIT
---

# Accessibility Axe CI Gate

Category: testing

## When to use

Accessibility regressions ship unnoticed. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Pages
- Wcag level
- Ci pipeline

## Steps

1. Run axe-core in Playwright tests on key pages.
2. Fail CI on serious/critical violations only initially.
3. Fix focus order and labels automated tools detect partially.
4. Manual screen reader pass quarterly with NVDA/VoiceOver.
5. Track violations trend, not just pass/fail.
6. Include keyboard-only journey tests.

## Outputs

- Accessibility gate in CI with manual complement.

## Limits and pitfalls

- Automated tools catch roughly a third of WCAG issues.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
