---
name: network-waterfall-optimization
description: "Use when: Page load waits on chained requests discovered too late."
license: MIT
---

# Network Waterfall Optimization

## When to use

Page load waits on chained requests discovered too late.

## Inputs

Waterfall trace; resource list; CDN/cache headers.

## Steps

1. Map request dependency chains and discovery order
2. Preload critical resources; inline truly critical CSS
3. Parallelize independent API calls; batch chatty ones
4. Fix cache headers for static assets
5. Re-measure on throttled network profile

## Output

Shorter waterfall with throttled-network evidence.

## Quality checks

- Critical path shortened
- cache headers verified
- throttled profile used

## Limits

Preloading everything defeats prioritization.
