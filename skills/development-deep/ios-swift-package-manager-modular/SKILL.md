---
name: ios-swift-package-manager-modular
description: "Use when: Modularising iOS app with Swift packages."
license: MIT
---

# iOS Swift Package Manager Modular

Category: platforms

## When to use

Modularising iOS app with Swift packages. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Feature modules
- Dependencies
- Build times

## Steps

1. Extract feature packages with public API surfaces.
2. Local packages in repo for fast iteration.
3. Binary targets for slow-changing third-party SDKs.
4. Dependency graph acyclic; shared core package at base.
5. CI builds packages independently with swift test.
6. Version internal packages only when consumed externally.

## Outputs

- Modular iOS app with faster incremental builds.

## Limits and pitfalls

- Over-modularisation creates public API bureaucracy.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
