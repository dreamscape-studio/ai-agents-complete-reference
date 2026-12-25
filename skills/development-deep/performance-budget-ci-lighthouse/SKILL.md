---
name: performance-budget-ci-lighthouse
description: "Use when: Web performance budgets enforced in CI."
license: MIT
---

# Performance Budget CI Lighthouse

Category: testing

## When to use

Web performance budgets enforced in CI. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Pages
- Metrics lcp/cls/inp
- Budgets

## Steps

1. Lighthouse CI assertions on key templates.
2. Bundle size budgets per route with size-limit.
3. Real user monitoring field data complements lab tests.
4. Performance regression PR comments with deltas.
5. Third-party script budget separate accounting.
6. Test on mid-tier Android throttling profile.

## Outputs

- Performance budgets gating merges.

## Limits and pitfalls

- Lab scores vary; use median of runs.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
