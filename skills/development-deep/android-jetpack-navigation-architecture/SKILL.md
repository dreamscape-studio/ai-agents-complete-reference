---
name: android-jetpack-navigation-architecture
description: "Use when: Android navigation graph complexity and deep links."
license: MIT
---

# Android Jetpack Navigation Architecture

Category: platforms

## When to use

Android navigation graph complexity and deep links. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Screens
- Nested graphs
- Arguments

## Steps

1. Type-safe navigation routes with serialisable arguments.
2. Nested graphs per feature with clear entry points.
3. Deep link handling tested per destination.
4. Single activity architecture with Compose navigation.
5. Back stack behaviour defined per flow exit points.
6. SavedStateHandle for process death restoration.

## Outputs

- Navigable Android app architecture.

## Limits and pitfalls

- Navigation component version changes API frequently.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
