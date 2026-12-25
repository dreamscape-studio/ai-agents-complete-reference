---
name: kotlin-coroutines-structured-concurrency
description: "Use when: Kotlin coroutines leak or swallow exceptions."
license: MIT
---

# Kotlin Coroutines Structured Concurrency

Category: languages

## When to use

Kotlin coroutines leak or swallow exceptions. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Scope hierarchy
- Dispatcher usage
- Android or server

## Steps

1. Use coroutineScope or supervisorScope deliberately per failure policy.
2. Inject dispatchers for testability; never hardcode Dispatchers.IO in logic.
3. Replace GlobalScope with lifecycle-bound scopes.
4. Handle CancellationException by rethrowing, never catching broadly.
5. Use Flow with collectLatest for UI state, StateFlow for hot state.
6. Test with runTest and StandardTestDispatcher virtual time.

## Outputs

- Structured concurrency with tested cancellation.

## Limits and pitfalls

- runBlocking in production code blocks threads and deadlocks easily.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
