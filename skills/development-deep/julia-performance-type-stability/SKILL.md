---
name: julia-performance-type-stability
description: "Use when: Julia code runs far slower than expected."
license: MIT
---

# Julia Performance Type Stability

Category: languages

## When to use

Julia code runs far slower than expected. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Hot functions
- Type annotations
- Allocations

## Steps

1. Check @code_warntype for red Any or Union instabilities.
2. Avoid global variables in hot loops; pass as arguments.
3. Preallocate arrays and use views instead of copies.
4. Use @btime from BenchmarkTools with interpolation of inputs.
5. Keep struct fields concrete types, parametrise where needed.
6. Profile allocations with --track-allocation=user.

## Outputs

- Type-stable hot path with benchmark evidence.

## Limits and pitfalls

- Type annotations on locals rarely help; stability of values matters.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
