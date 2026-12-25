---
name: swift-concurrency-actors
description: "Use when: Swift data races under strict concurrency checking."
license: MIT
---

# Swift Concurrency Actors

Category: languages

## When to use

Swift data races under strict concurrency checking. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Swift version
- Shared mutable state
- Ui updates

## Steps

1. Isolate shared state in actors; mark UI types @MainActor.
2. Make model types Sendable with value semantics where possible.
3. Replace completion handlers with async/await and AsyncSequence.
4. Audit nonisolated unsafe escape hatches one by one.
5. Use Task cancellation checks in long loops.
6. Build with complete strict concurrency checking in CI.

## Outputs

- Race-free Swift under strict checking.

## Limits and pitfalls

- Actors prevent races but not logical interleaving bugs.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
