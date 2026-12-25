---
name: api-rate-limiting-design
description: "Use when: Abuse or noisy clients threaten shared capacity."
license: MIT
---

# API Rate Limiting Design

## When to use

Abuse or noisy clients threaten shared capacity.

## Inputs

Traffic patterns; client tiers; abuse history.

## Steps

1. Set limits by identity tier, not just IP
2. Choose algorithm: token bucket vs fixed window by burst tolerance
3. Return limit headers and retry-after
4. Protect expensive endpoints with stricter budgets
5. Monitor false-positive impact on legit clients

## Output

Rate limits with headers and monitoring.

## Quality checks

- Tiered limits
- retry guidance returned
- legit impact measured

## Limits

IP-only limits punish shared NAT and miss distributed abuse.
