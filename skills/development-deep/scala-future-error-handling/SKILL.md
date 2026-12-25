---
name: scala-future-error-handling
description: "Use when: Scala Futures lose errors or block threads."
license: MIT
---

# Scala Future Error Handling

Category: languages

## When to use

Scala Futures lose errors or block threads. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Executioncontext choice
- Blocking calls
- Library stack

## Steps

1. Use dedicated ExecutionContext for blocking JDBC calls.
2. Recover with typed errors instead of Try.get everywhere.
3. Avoid Await.result outside main and tests.
4. Compose with for-comprehensions over nested flatMap chains.
5. Migrate hot paths to cats-effect IO if cancellation matters.
6. Test failure paths with ScalaTest future patience config.

## Outputs

- Non-blocking composition with explicit error channels.

## Limits and pitfalls

- Future is eager; lazy effects need IO or ZIO semantics.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
