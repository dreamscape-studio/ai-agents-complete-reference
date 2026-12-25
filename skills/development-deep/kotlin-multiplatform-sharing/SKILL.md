---
name: kotlin-multiplatform-sharing
description: "Use when: Sharing logic between Android and iOS with KMP."
license: MIT
---

# Kotlin Multiplatform Sharing

Category: mobile

## When to use

Sharing logic between Android and iOS with KMP. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Shared domain
- Platform apis
- Team skills

## Steps

1. Share domain and data layers; keep UI native initially.
2. Define expect/actual for platform specifics like dates.
3. Use kotlinx.serialization and coroutines in common code.
4. Publish XCFramework for iOS integration via SPM.
5. Test common code once, platform code per target.
6. Measure build time impact on both platforms.

## Outputs

- Shared KMP module consumed by both apps.

## Limits and pitfalls

- KMP iOS debugging and stack traces lag native tooling.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
