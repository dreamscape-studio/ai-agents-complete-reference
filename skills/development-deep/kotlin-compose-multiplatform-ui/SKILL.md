---
name: kotlin-compose-multiplatform-ui
description: "Use when: Compose Multiplatform shared UI Android iOS desktop."
license: MIT
---

# Kotlin Compose Multiplatform UI

Category: languages

## When to use

Compose Multiplatform shared UI Android iOS desktop. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Screens shared
- Platform specifics
- Resources

## Steps

1. Share UI composables; expect/actual for platform widgets.
2. Resources via Compose resources library strings/images.
3. Navigation library multiplatform compatible choice.
4. Test shared UI with compose test on desktop target fast.
5. Platform look-and-feel adaptations where users expect native.
6. Build iOS framework integration via CocoaPods/SPM.

## Outputs

- Shared Compose UI across platforms.

## Limits and pitfalls

- iOS Compose maturity lags Android; verify feature needs.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
