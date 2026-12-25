---
name: crystal-concurrency-fibers
description: "Use when: Crystal fibers and channels concurrency design."
license: MIT
---

# Crystal Concurrency Fibers

Category: languages

## When to use

Crystal fibers and channels concurrency design. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Io workloads
- Parallelism preview needs

## Steps

1. Spawn fibers communicating via Channel typed messages.
2. Select with timeout for multiplexed waits.
3. Avoid shared mutable state across fibers; message pass.
4. Use preview_mt flag cautiously for multi-threading.
5. HTTP server handler fibers per connection via stdlib.
6. Benchmark fiber vs thread memory per connection.

## Outputs

- Fiber-concurrent Crystal service.

## Limits and pitfalls

- Crystal ecosystem smaller; shard availability checks needed.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
