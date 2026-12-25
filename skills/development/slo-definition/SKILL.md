---
name: slo-definition
description: "Use when: Reliability targets are vibes; error budget decisions impossible."
license: MIT
---

# SLO Definition

## When to use

Reliability targets are vibes; error budget decisions impossible.

## Inputs

User journeys; current reliability data; business tolerance.

## Steps

1. Pick service-level indicators users actually feel
2. Set targets from user tolerance and current baseline
3. Define measurement window and exclusion rules
4. Compute error budget and policy when exhausted
5. Review targets quarterly against incident reality

## Output

SLIs, SLOs, and error-budget policy.

## Quality checks

- Indicators user-centric
- budget policy agreed before exhaustion
- baseline measured

## Limits

100 percent SLO is a decision to never ship.
