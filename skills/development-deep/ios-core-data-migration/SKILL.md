---
name: ios-core-data-migration
description: "Use when: Core Data model changes crash existing installs."
license: MIT
---

# iOS Core Data Migration

Category: mobile

## When to use

Core Data model changes crash existing installs. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Model versions
- Store type
- Migration complexity

## Steps

1. Version the model and keep old versions in bundle.
2. Use lightweight migration for additive changes only.
3. Write mapping models for renames and transforms.
4. Test migration with store created by previous app version.
5. Enable WAL and test concurrent context saves.
6. Plan rollback: old app cannot read new store.

## Outputs

- Safe Core Data migration tested on real stores.

## Limits and pitfalls

- Lightweight migration fails silently into crash on complex changes.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
