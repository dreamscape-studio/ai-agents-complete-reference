---
name: mobile-crash-reporting-triage
description: "Use when: Mobile crashes prioritised by user impact not count."
license: MIT
---

# Mobile Crash Reporting Triage

Category: mobile

## When to use

Mobile crashes prioritised by user impact not count. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Crashlytics/sentry data
- Releases
- User segments

## Steps

1. Group crashes by fatality and affected users percentage.
2. Symbolicate dSYM/mapping files uploaded per build automatically.
3. Alert on crash-free users dropping below threshold per release.
4. Link crashes to release version and rollout percentage.
5. Reproduce top crash with device/OS matrix from reports.
6. Halt staged rollout when crash spike detected.

## Outputs

- Crash triage process tied to rollout decisions.

## Limits and pitfalls

- Non-fatal errors logged excessively bury real crashes.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
