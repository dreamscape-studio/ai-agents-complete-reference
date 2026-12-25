---
name: android-compose-state-hoisting
description: "Use when: Jetpack Compose screens recompose excessively or lose state."
license: MIT
---

# Android Compose State Hoisting

Category: mobile

## When to use

Jetpack Compose screens recompose excessively or lose state. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Screen composables
- Viewmodel
- State flows

## Steps

1. Hoist state to ViewModel exposing StateFlow of UI state.
2. Pass events up as lambdas; composables stay stateless where possible.
3. Use rememberSaveable for UI state surviving process death.
4. Mark stable types or use immutable collections for parameters.
5. Profile recompositions with Layout Inspector counts.
6. Test composables with Compose test rule and semantics.

## Outputs

- Hoisted state with measured recomposition.

## Limits and pitfalls

- Collecting flows without lifecycle awareness wastes resources.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
