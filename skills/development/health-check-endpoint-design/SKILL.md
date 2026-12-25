---
name: health-check-endpoint-design
description: "Use when: Load balancers/orchestrators need meaningful health signals."
license: MIT
---

# Health Check Endpoint Design

## When to use

Load balancers/orchestrators need meaningful health signals.

## Inputs

Dependencies; startup behavior; failure modes.

## Steps

1. Separate liveness (process alive) from readiness (can serve)
2. Readiness checks critical dependencies with timeouts
3. Avoid cascading failure: dependency down should not kill all pods
4. Cache dependency checks briefly to prevent stampede
5. Return structured detail for humans, simple status for machines

## Output

Health endpoints distinguishing liveness/readiness.

## Quality checks

- Cascade risk addressed
- checks timed out
- structured detail

## Limits

Deep health checks during DB outage restart-loop the fleet.
