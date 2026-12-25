---
name: csharp-async-await-pitfalls
description: "Use when: C# async code deadlocks or swallows exceptions."
license: MIT
---

# C# Async Await Pitfalls

Category: languages

## When to use

C# async code deadlocks or swallows exceptions. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Sync contexts
- Library vs app code
- Configureawait usage

## Steps

1. Never block with .Result or .Wait on async code.
2. Add ConfigureAwait(false) in library code paths.
3. Return Task not async void except event handlers.
4. Propagate CancellationToken through every async layer.
5. Use ValueTask only for hot paths with synchronous completion.
6. Analyse with AsyncFixer or Meziantou.Analyzer rules.

## Outputs

- Deadlock-free async with cancellation propagation.

## Limits and pitfalls

- Fire-and-forget tasks need explicit exception observation.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
