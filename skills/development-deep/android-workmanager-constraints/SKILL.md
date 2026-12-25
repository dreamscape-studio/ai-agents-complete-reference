---
name: android-workmanager-constraints
description: "Use when: Background Android work runs late or drains battery."
license: MIT
---

# Android Workmanager Constraints

Category: mobile

## When to use

Background Android work runs late or drains battery. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Work types
- Constraints
- Expedited needs

## Steps

1. Choose OneTime vs Periodic with minimum 15 minute period.
2. Set constraints: network, charging, battery not low.
3. Use expedited work only for user-visible urgent tasks.
4. Chain workers with input/output Data under size limits.
5. Observe WorkInfo states and handle retry with backoff policy.
6. Test with WorkManagerTestInitHelper and TestDriver.

## Outputs

- Constraint-aware background work.

## Limits and pitfalls

- OEM battery savers still defer work unpredictably.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
