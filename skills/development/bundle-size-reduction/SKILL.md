---
name: bundle-size-reduction
description: "Use when: Web bundle growth hurts load time on real devices/networks."
license: MIT
---

# Bundle Size Reduction

## When to use

Web bundle growth hurts load time on real devices/networks.

## Inputs

Bundle analyzer output; route map; performance budget.

## Steps

1. Analyze bundle by dependency and route
2. Find duplicated libraries and oversized transitive deps
3. Lazy-load route-level and rarely used features
4. Replace heavy deps with lighter or native alternatives
5. Set CI size budget per route

## Output

Smaller bundles with enforced budget.

## Quality checks

- Per-route sizes reported
- duplicates removed
- budget in CI

## Limits

Do not split so aggressively that request count hurts more.
