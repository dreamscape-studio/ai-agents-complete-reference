---
name: node-worker-threads-pool
description: "Use when: CPU-heavy Node tasks block request handling."
license: MIT
---

# Node Worker Threads Pool

Category: languages

## When to use

CPU-heavy Node tasks block request handling. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Task payload size
- Cpu cores
- Latency budget

## Steps

1. Create a worker pool sized to os.availableParallelism minus one.
2. Pass data via structured clone; use SharedArrayBuffer only with Atomics care.
3. Queue tasks with backpressure and reject when queue is full.
4. Handle worker exit and respawn with task retry limits.
5. Measure serialisation cost; small tasks may be faster inline.
6. Expose pool metrics: queue depth, task duration, worker restarts.

## Outputs

- Bounded worker pool with backpressure and metrics.

## Limits and pitfalls

- Workers do not help I/O-bound work; use async I/O instead.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
