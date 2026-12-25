---
name: haskell-typeclass-design
description: "Use when: Haskell typeclasses proliferate or leak abstractions."
license: MIT
---

# Haskell Typeclass Design

Category: languages

## When to use

Haskell typeclasses proliferate or leak abstractions. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Domain operations
- Instance coherence
- Library api

## Steps

1. Prefer concrete functions until two real instances exist.
2. Use newtypes to give distinct instances for same underlying type.
3. Avoid orphan instances; define class or type in same module.
4. Check laws with QuickCheck properties per instance.
5. Use deriving strategies explicitly: stock, newtype, anyclass.
6. Document laws in Haddock beside the class.

## Outputs

- Lawful typeclasses with property tests.

## Limits and pitfalls

- Typeclass-heavy APIs produce unreadable error messages.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
