---
name: java-records-sealed-types
description: "Use when: Java DTOs and hierarchies drown in boilerplate."
license: MIT
---

# Java Records Sealed Types

Category: languages

## When to use

Java DTOs and hierarchies drown in boilerplate. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Domain model
- Pattern matching needs
- Serialisation

## Steps

1. Model immutable data as records with compact constructor validation.
2. Use sealed interfaces for closed hierarchies like payment methods.
3. Exhaustive switch pattern matching removes default branches.
4. Check Jackson and JPA support before using records as entities.
5. Avoid records for mutable entities needing identity semantics.
6. Add equals/hashCode tests only where custom logic exists.

## Outputs

- Boilerplate-free model with exhaustive handling.

## Limits and pitfalls

- Records are shallowly immutable; mutable components still leak.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
