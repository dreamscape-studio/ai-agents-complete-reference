---
name: snapshot-testing-discipline
description: "Use when: Snapshot tests rubber-stamped without review."
license: MIT
---

# Snapshot Testing Discipline

Category: testing

## When to use

Snapshot tests rubber-stamped without review. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Components
- Snapshot size
- Update workflow

## Steps

1. Keep snapshots small and focused on contract surface.
2. Review snapshot diffs like code; never bulk update blindly.
3. Serialise deterministic: sort keys, freeze dates/ids.
4. Prefer explicit assertions for behaviour; snapshots for structure.
5. Delete obsolete snapshots with --ci flag in pipeline.
6. Name snapshots by scenario not component default.

## Outputs

- Meaningful snapshots reviewed in diffs.

## Limits and pitfalls

- Large snapshots train reviewers to ignore changes.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
