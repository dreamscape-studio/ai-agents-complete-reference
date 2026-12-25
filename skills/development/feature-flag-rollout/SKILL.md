---
name: feature-flag-rollout
description: "Use when: Risky feature needs gradual exposure and instant kill switch."
license: MIT
---

# Feature Flag Rollout

## When to use

Risky feature needs gradual exposure and instant kill switch.

## Inputs

Feature; user segments; metrics; flag system.

## Steps

1. Define flag with owner, expiry, and default state
2. Roll out by percentage/segment watching guardrail metrics
3. Kill switch tested before first exposure
4. Clean up flag and dead path after full rollout
5. Audit stale flags monthly

## Output

Flag rollout plan with cleanup date.

## Quality checks

- Kill switch tested
- guardrails watched
- cleanup scheduled

## Limits

Permanent flags become untestable configuration spaghetti.
