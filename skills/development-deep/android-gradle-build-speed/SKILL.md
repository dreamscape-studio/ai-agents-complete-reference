---
name: android-gradle-build-speed
description: "Use when: Android Gradle builds take minutes per iteration."
license: MIT
---

# Android Gradle Build Speed

Category: mobile

## When to use

Android Gradle builds take minutes per iteration. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Module graph
- Plugins
- Build cache state

## Steps

1. Enable build cache and configuration cache; fix incompatibilities.
2. Modularise by feature to parallelise and cache modules.
3. Use KSP instead of kapt where processors support it.
4. Profile with gradle --profile and build scans.
5. Avoid dynamic dependency versions defeating cache.
6. Increase daemon heap based on scan memory data.

## Outputs

- Faster builds measured by scan comparison.

## Limits and pitfalls

- Configuration cache breaks plugins capturing Project state.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
