---
name: edge-computing-cloudflare-workers
description: "Use when: Cloudflare Workers edge functions design limits."
license: MIT
---

# Edge Computing Cloudflare Workers

Category: cloud

## When to use

Cloudflare Workers edge functions design limits. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Routes
- Kv/d1/r2 storage
- Cpu limits

## Steps

1. Keep handler CPU under limits; offload heavy work to origin/queues.
2. Cache API at edge with explicit TTL and purge strategy.
3. KV for read-heavy config, D1 for relational edge data, R2 for objects.
4. Durable Objects for coordination and websocket state.
5. Wrangler local dev with miniflare bindings parity.
6. Observe tail logs and analytics per route.

## Outputs

- Edge functions with storage matched to consistency needs.

## Limits and pitfalls

- Edge CPU and subrequest limits shape architecture hard.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
