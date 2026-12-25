---
name: move-language-resource-model
description: "Use when: Move contracts must preserve asset scarcity invariants."
license: MIT
---

# Move Language Resource Model

Category: languages

## When to use

Move contracts must preserve asset scarcity invariants. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Resource types
- Abilities
- Module design

## Steps

1. Give assets key+store only where transfer is intended.
2. Drop ability absent so resources cannot be silently destroyed.
3. Write Move prover specs for balance conservation.
4. Test abort conditions for unauthorised access paths.
5. Separate capability objects from data objects.
6. Review generic type parameters for phantom-type confusion.

## Outputs

- Resource-safe Move module with prover specs.

## Limits and pitfalls

- Abilities granted casually break scarcity guarantees.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
