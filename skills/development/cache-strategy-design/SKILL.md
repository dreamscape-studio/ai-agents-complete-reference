---
name: cache-strategy-design
description: "Use when: Repeated expensive work needs caching without stale-data bugs."
license: MIT
---

# Cache Strategy Design

## When to use

Repeated expensive work needs caching without stale-data bugs.

## Inputs

Access patterns; data volatility; invalidation triggers.

## Steps

1. Classify data by volatility and read/write ratio
2. Choose layer: memory, CDN, database, or HTTP cache
3. Define TTL plus explicit invalidation events
4. Design stampede protection for hot keys
5. Decide stale-while-revalidate tolerance per data type

## Output

Cache design with invalidation and stampede rules.

## Quality checks

- Hit ratio target stated
- invalidation triggers enumerated
- stale tolerance explicit

## Limits

Caching without an invalidation story creates correctness bugs.
