---
name: cache-stampede-protection
description: "Use when: Cache stampede when hot key expires under load."
license: MIT
---

# Cache Stampede Protection

Category: systems

## When to use

Cache stampede when hot key expires under load. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Cache layer
- Hot keys
- Origin capacity

## Steps

1. Request coalescing single-flight per key.
2. Stale-while-revalidate serving stale during refresh.
3. Probabilistic early expiration jitter per key.
4. Negative caching for missing hot keys.
5. Origin concurrency limit during regeneration.
6. Load test expiry moment traffic spike.

## Outputs

- Stampede-proof hot key caching.

## Limits and pitfalls

- Locking regeneration can deadlock on holder crash; TTL locks.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
