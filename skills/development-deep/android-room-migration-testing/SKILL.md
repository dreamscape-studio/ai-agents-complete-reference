---
name: android-room-migration-testing
description: "Use when: Room database migrations crash on upgrade."
license: MIT
---

# Android Room Migration Testing

Category: mobile

## When to use

Room database migrations crash on upgrade. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Schema versions
- Exported schemas
- Migration paths

## Steps

1. Export schema JSON per version into version control.
2. Write Migration objects with explicit SQL, test each path.
3. Use MigrationTestHelper with real old database files.
4. Never fallbackToDestructiveMigration in production builds.
5. Test upgrade from every shipped version, not just previous.
6. Verify data preservation assertions after migration.

## Outputs

- Tested Room migrations preserving user data.

## Limits and pitfalls

- Auto-migrations cannot infer renames without specs.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
