---
name: cpp-raii-resource-design
description: "Use when: C++ resources leak when exceptions cross boundaries."
license: MIT
---

# C++ Raii Resource Design

Category: languages

## When to use

C++ resources leak when exceptions cross boundaries. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Resource types
- Exception policy
- Legacy raw pointers

## Steps

1. Wrap every resource in RAII class with deleted copy, defined move.
2. Use unique_ptr by default, shared_ptr only for true shared ownership.
3. Mark destructors noexcept and handle cleanup errors inside.
4. Apply rule of five or rule of zero per class consistently.
5. Use std::lock_guard and scoped locks instead of manual mutex calls.
6. Enable clang-tidy modernize and cppcoreguidelines checks.

## Outputs

- Exception-safe RAII throughout the module.

## Limits and pitfalls

- RAII does not fix logic errors like use-after-move.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
