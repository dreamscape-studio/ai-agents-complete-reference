---
name: visual-regression-setup
description: "Use when: UI changes break layouts invisibly to code review."
license: MIT
---

# Visual Regression Setup

## When to use

UI changes break layouts invisibly to code review.

## Inputs

Key screens/states; viewport matrix; tooling.

## Steps

1. Select screens/states by importance incl. empty/error
2. Freeze time/randomness/animations
3. Set diff thresholds and intentional-change review flow
4. Cover real layout breakpoints only
5. Version baselines with named ownership

## Output

Deterministic baselines with review workflow.

## Quality checks

- Reproducible captures
- intentional diffs reviewable
- masks justified

## Limits

Do not baseline every screen; upkeep outgrows protection.
