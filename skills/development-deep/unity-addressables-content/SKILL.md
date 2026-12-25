---
name: unity-addressables-content
description: "Use when: Unity content updates without full app resubmission."
license: MIT
---

# Unity Addressables Content

Category: game

## When to use

Unity content updates without full app resubmission. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Asset groups
- Remote hosting
- Versioning

## Steps

1. Group Addressables by update frequency and size.
2. Host remote catalog and bundles on CDN with cache control.
3. Load and release handles symmetrically to avoid memory growth.
4. Version catalogs and test update from previous build.
5. Preload critical bundles during loading screen.
6. Handle download failures with retry and offline fallback.

## Outputs

- Remote content pipeline with tested updates.

## Limits and pitfalls

- Addressables misconfiguration ships duplicate assets in build.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
