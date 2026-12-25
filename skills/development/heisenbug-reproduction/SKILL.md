---
name: heisenbug-reproduction
description: "Use when: Bug vanishes under debugger or logging; reproduction is elusive."
license: MIT
---

# Heisenbug Reproduction

## When to use

Bug vanishes under debugger or logging; reproduction is elusive.

## Inputs

Bug reports; environment differences; timing sensitivity.

## Steps

1. List environmental deltas: timing, load, data size, config
2. Add low-overhead structured logging at decision points
3. Bisect by feature flags or config toggles
4. Automate a stress harness that triggers it statistically
5. Narrow to minimal trigger before attempting fix

## Output

Reliable reproduction harness or narrowed trigger conditions.

## Quality checks

- Trigger rate measured
- minimal conditions stated
- fix verified against harness

## Limits

Do not ship a guessed fix for an unreproduced bug without labeling it as such.
