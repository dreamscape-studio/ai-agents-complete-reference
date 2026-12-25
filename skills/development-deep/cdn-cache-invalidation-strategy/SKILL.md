---
name: cdn-cache-invalidation-strategy
description: "Use when: CDN serves stale content or origin overloads on purge."
license: MIT
---

# CDN Cache Invalidation Strategy

Category: cloud

## When to use

CDN serves stale content or origin overloads on purge. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Content types
- Ttls
- Purge api
- Surrogate keys

## Steps

1. Version static assets by content hash with immutable caching.
2. Tag responses with surrogate keys for grouped purges.
3. Stale-while-revalidate for HTML with short TTL.
4. Purge by key on publish events from CMS webhook.
5. Shield origin with tiered caching where available.
6. Test purge propagation time across regions.

## Outputs

- Cache strategy balancing freshness and origin load.

## Limits and pitfalls

- Purging everything on deploy causes thundering herd.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
