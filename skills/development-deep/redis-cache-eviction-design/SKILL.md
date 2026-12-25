---
name: redis-cache-eviction-design
description: "Use when: Redis cache evicts hot keys or grows unbounded."
license: MIT
---

# Redis Cache Eviction Design

Category: databases

## When to use

Redis cache evicts hot keys or grows unbounded. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Key patterns
- Ttls
- Memory limit
- Hit ratio

## Steps

1. Set maxmemory and policy allkeys-lru or volatile-ttl deliberately.
2. Apply TTL jitter to prevent synchronised expiry stampedes.
3. Use cache-aside with negative caching for missing keys.
4. Monitor hit ratio, evicted_keys and memory fragmentation.
5. Separate cache instance from queue/session Redis roles.
6. Protect stampede with request coalescing or stale-while-revalidate.

## Outputs

- Cache with measured hit ratio and bounded memory.

## Limits and pitfalls

- Redis as cache and source of truth in one instance risks data loss.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
