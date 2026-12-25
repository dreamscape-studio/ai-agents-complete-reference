---
name: flutter-riverpod-architecture
description: "Use when: Flutter app state scattered across setState and globals."
license: MIT
---

# Flutter Riverpod Architecture

Category: mobile

## When to use

Flutter app state scattered across setState and globals. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Feature list
- Async data
- Navigation

## Steps

1. Model providers per feature; keep widgets consumer-only.
2. Use AsyncNotifier for loading/error/data states.
3. Override providers in tests with ProviderContainer.
4. Dispose autoDispose providers for screen-scoped state.
5. Generate providers with riverpod_generator for type safety.
6. Avoid reading providers in build of non-consumer widgets.

## Outputs

- Riverpod architecture with testable providers.

## Limits and pitfalls

- Provider graphs become spaghetti without feature boundaries.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
