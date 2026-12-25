---
name: flaky-test-hunt
description: "Use when: Tests pass and fail on identical code, eroding suite trust."
license: MIT
---

# Flaky Test Hunt

## When to use

Tests pass and fail on identical code, eroding suite trust.

## Inputs

CI failure history; test code; shared resources.

## Steps

1. Rank flaky tests by failure rate; worst first
2. Reproduce via repeat runs and shuffled order
3. Hunt time, randomness, shared state, async races, network
4. Fix cause in test or product; no blind retries
5. Verify with many consecutive runs before unquarantining

## Output

Root-cause fix with repeat-run evidence.

## Quality checks

- Cause named/fixed
- dozens of consecutive passes
- no retry masking

## Limits

Quarantine needs owner and expiry, not permanence.
