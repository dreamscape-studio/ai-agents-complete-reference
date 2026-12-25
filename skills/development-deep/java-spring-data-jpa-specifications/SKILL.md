---
name: java-spring-data-jpa-specifications
description: "Use when: Dynamic JPA queries without string concatenation."
license: MIT
---

# Java Spring Data Jpa Specifications

Category: languages

## When to use

Dynamic JPA queries without string concatenation. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Filters complexity
- Entities
- Pagination

## Steps

1. Specification composition with and/or combinators.
2. Criteria API type-safe metamodel generated sources.
3. Fetch joins in specifications cautiously with distinct.
4. Count query optimisation for pagination totals.
5. Test specifications against Testcontainers database.
6. Index columns used in common filter combinations.

## Outputs

- Composable dynamic queries type-safely.

## Limits and pitfalls

- Specifications can hide N+1 fetch problems.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
