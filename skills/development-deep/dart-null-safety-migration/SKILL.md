---
name: dart-null-safety-migration
description: "Use when: Dart package migration to sound null safety."
license: MIT
---

# Dart Null Safety Migration

Category: languages

## When to use

Dart package migration to sound null safety. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Dependencies readiness
- Api nullability
- Flutter version

## Steps

1. Run dart migrate tool then hand-review promoted types.
2. Decide nullable vs required per field from real data, not convenience.
3. Replace late with initialised or nullable where lifecycle is unclear.
4. Upgrade dependencies to null-safe versions first.
5. Remove // @dart=2.9 opt-outs file by file.
6. Run dart analyze with strict casts enabled.

## Outputs

- Sound null-safe package with no opt-outs.

## Limits and pitfalls

- late variables convert compile errors into runtime crashes.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
