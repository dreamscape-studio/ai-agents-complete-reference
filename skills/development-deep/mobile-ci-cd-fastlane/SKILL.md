---
name: mobile-ci-cd-fastlane
description: "Use when: Mobile release automation with Fastlane lanes."
license: MIT
---

# Mobile CI Cd Fastlane

Category: mobile

## When to use

Mobile release automation with Fastlane lanes. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Platforms
- Signing
- Store tracks
- Changelog

## Steps

1. Lanes for test, beta, release with shared setup.
2. Match for iOS certificates/profiles in private repo.
3. Gradle tasks wrapped for Android bundle builds.
4. Upload to TestFlight/Play internal track automatically on tag.
5. Screenshot automation snapshot/screengrab per locale.
6. Secrets in CI vault; never in Fastfile committed.

## Outputs

- Automated beta releases from CI tags.

## Limits and pitfalls

- Store review still manual gate beyond automation.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
