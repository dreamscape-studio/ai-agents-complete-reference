---
name: test-speed-optimization
description: "Use when: Suite slowness makes developers skip it locally."
license: MIT
---

# Test Speed Optimization

## When to use

Suite slowness makes developers skip it locally.

## Inputs

Timing report; slowest tests; CI config.

## Steps

1. Profile per-test time; worst offenders first
2. Remove real sleeps/network/oversized fixtures from unit tests
3. Parallelize after fixing shared-state assumptions
4. Split fast feedback from slow thorough tiers
5. Track duration in CI against creep

## Output

Faster suite with enforced duration budget.

## Quality checks

- Top slow tests named/addressed
- parallel stable
- duration tracked

## Limits

Move slow valuable tests to right tier; do not delete for a number.
