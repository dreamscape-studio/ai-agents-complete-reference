---
name: cpp20-coroutines-async
description: "Use when: C++20 coroutines for async IO design."
license: MIT
---

# Cpp20 Coroutines Async

Category: languages

## When to use

C++20 coroutines for async IO design. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Compiler support
- Io library
- Lifetime rules

## Steps

1. Use asio awaitable or cppcoro abstractions over raw promise types.
2. Careful lifetime: coroutine frame outlives references captured.
3. Cancellation via asio cancellation signals.
4. Avoid detached coroutines without owner tracking.
5. Test with sanitizers for use-after-free in frames.
6. Benchmark vs callback version for overhead.

## Outputs

- Coroutine async code lifetime-safe.

## Limits and pitfalls

- Coroutine debugging tooling still immature.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
