---
name: fortran-modern-scientific-code
description: "Use when: Modernising Fortran scientific simulation code."
license: MIT
---

# Fortran Modern Scientific Code

Category: languages

## When to use

Modernising Fortran scientific simulation code. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Compiler gfortran/ifort
- Modules
- Arrays

## Steps

1. Use modules with implicit none and explicit interfaces.
2. Array syntax whole-array operations for vectorisation.
3. kind parameters for portable precision selected_real_kind.
4. Coarrays or MPI for parallelism decision documented.
5. Unit test with pFUnit or Vegetables framework.
6. Profile with gprof/perf; check vectorisation reports.

## Outputs

- Modern Fortran simulation maintainable.

## Limits and pitfalls

- Legacy common blocks and goto need gradual isolation.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
