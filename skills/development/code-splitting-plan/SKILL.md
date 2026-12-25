---
name: code-splitting-plan
description: "Use when: Initial bundle loads code most sessions never use."
license: MIT
---

# Code Splitting Plan

## When to use

Initial bundle loads code most sessions never use.

## Inputs

Route usage analytics; bundle report; device profile.

## Steps

1. Split by route first, then by heavy rarely used features
2. Prefetch likely next routes on idle/hover
3. Watch chunk count vs request overhead tradeoff
4. Measure time-to-interactive before/after on mid device
5. Set per-route budget in CI

## Output

Split plan with measured TTI improvement.

## Quality checks

- Route chunks lazy
- prefetch bounded
- budget enforced

## Limits

Splitting tiny shared code into many chunks hurts caching.
