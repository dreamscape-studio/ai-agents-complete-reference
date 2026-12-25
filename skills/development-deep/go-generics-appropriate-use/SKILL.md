---
name: go-generics-appropriate-use
description: "Use when: Go generics overuse or underuse in codebase."
license: MIT
---

# Go Generics Appropriate Use

Category: languages

## When to use

Go generics overuse or underuse in codebase. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Data structures
- Algorithms
- Go version

## Steps

1. Use generics for containers and slice/map helper functions.
2. Prefer concrete types when behaviour differs per type.
3. Constraints with type sets from golang.org/x/exp/constraints patterns.
4. Avoid generic methods limitation; design functions instead.
5. Measure compile time impact in large packages.
6. Document type parameters meaning in godoc.

## Outputs

- Generics where they remove real duplication.

## Limits and pitfalls

- Generic code harder to debug; keep surface small.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
