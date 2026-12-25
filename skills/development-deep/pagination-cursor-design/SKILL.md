---
name: pagination-cursor-design
description: "Use when: Offset pagination breaks on large changing datasets."
license: MIT
---

# Pagination Cursor Design

Category: systems

## When to use

Offset pagination breaks on large changing datasets. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Dataset size
- Sort order
- Clients

## Steps

1. Cursor encoding sort key plus tiebreaker ID.
2. Opaque base64 cursor with version field.
3. Stable sort required; index matches cursor predicate.
4. Limit page size maximum enforced server-side.
5. Forward/backward navigation semantics documented.
6. Test inserts during pagination no duplicates/skips.

## Outputs

- Cursor pagination stable under writes.

## Limits and pitfalls

- Random page access impossible with cursors; UI must adapt.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
