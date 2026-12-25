---
name: android-app-bundle-dynamic-delivery
description: "Use when: Android dynamic feature modules for install size."
license: MIT
---

# Android App Bundle Dynamic Delivery

Category: platforms

## When to use

Android dynamic feature modules for install size. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Features
- Install-time vs on-demand split

## Steps

1. Mark rarely used features on-demand delivery modules.
2. Handle SplitInstallManager states and user confirmation for large modules.
3. Conditional delivery by device features like AR or camera.
4. Test module install flows on Play internal track.
5. Keep base module lean; measure per-module size.
6. Fallback UX when module download fails offline.

## Outputs

- Dynamic delivery reducing initial install size.

## Limits and pitfalls

- On-demand modules complicate navigation and testing matrix.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
