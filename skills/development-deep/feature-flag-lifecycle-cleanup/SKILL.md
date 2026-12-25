---
name: feature-flag-lifecycle-cleanup
description: "Use when: Feature flags accumulate as permanent dead code."
license: MIT
---

# Feature Flag Lifecycle Cleanup

Category: devtools

## When to use

Feature flags accumulate as permanent dead code. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Flag inventory
- Owners
- Rollout states

## Steps

1. Every flag has owner and expiry date at creation.
2. Remove flag and losing branch after full rollout period.
3. Search codebase for stale flags monthly automated report.
4. Flags for release decoupling, not long-term configuration.
5. Kill switches separate category with permanent status.
6. Test both flag states until removal.

## Outputs

- Flag inventory with cleanup cadence.

## Limits and pitfalls

- Flag combinations explode test matrix if flags interact.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
