---
name: sre-error-budget-policy
description: "Use when: SLOs exist but do not influence release decisions."
license: MIT
---

# SRE Error Budget Policy

Category: cloud

## When to use

SLOs exist but do not influence release decisions. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Slis
- Slo targets
- Incident history

## Steps

1. Define SLIs from user journeys, not server metrics.
2. Set SLO window 30 days with error budget calculation.
3. Policy: budget exhausted freezes features for reliability work.
4. Burn-rate alerts multi-window for fast and slow leaks.
5. Review budget monthly with product and engineering.
6. Exclude planned maintenance transparently, not silently.

## Outputs

- Error budget policy tied to release gates.

## Limits and pitfalls

- SLO 100 percent is wrong target; cost explodes near perfection.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
