---
name: flaky-test-quarantine-process
description: "Use when: Flaky tests erode trust in CI signal."
license: MIT
---

# Flaky Test Quarantine Process

Category: testing

## When to use

Flaky tests erode trust in CI signal. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Flaky rate
- Test ownership
- Ci data

## Steps

1. Detect flakiness via rerun analytics per test.
2. Quarantine flaky tests to non-blocking suite with owner and deadline.
3. Fix root causes: timing, shared state, external services.
4. Retry logic only as detection aid, not permanent mask.
5. Track flake rate as team metric with target.
6. Delete tests whose value below maintenance cost.

## Outputs

- Quarantine process restoring CI trust.

## Limits and pitfalls

- Quarantine without fix deadlines becomes test graveyard.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
