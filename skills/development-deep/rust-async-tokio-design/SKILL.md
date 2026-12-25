---
name: rust-async-tokio-design
description: "Use when: Tokio service deadlocks or spawns unbounded tasks."
license: MIT
---

# Rust Async Tokio Design

Category: languages

## When to use

Tokio service deadlocks or spawns unbounded tasks. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Runtime flavour
- Blocking calls
- Channel usage

## Steps

1. Use #[tokio::main] multi_thread only when parallelism is needed.
2. Bound every mpsc channel; unbounded channels hide backpressure bugs.
3. Wrap blocking code in spawn_blocking with a semaphore limit.
4. Use tokio::select! with cancellation safety checked per branch.
5. Instrument with tokio-console to find tasks stuck on poll.
6. Apply timeouts to every external await point.

## Outputs

- Bounded, cancellable Tokio task topology.

## Limits and pitfalls

- Holding a std MutexGuard across .await deadlocks or fails to compile for good reason.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
