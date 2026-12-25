---
name: mongodb-schema-design-patterns
description: "Use when: MongoDB schema copied from relational tables performs poorly."
license: MIT
---

# MongoDB Schema Design Patterns

Category: databases

## When to use

MongoDB schema copied from relational tables performs poorly. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Access patterns
- Document size
- Update frequency

## Steps

1. Design around queries: embed data read together.
2. Bucket time-series data to bound document growth.
3. Use extended reference pattern for frequently joined fields.
4. Index compound fields matching query sort order.
5. Watch 16MB document limit with unbounded arrays.
6. Validate with explain plan stage COLLSCAN elimination.

## Outputs

- Access-pattern-driven Mongo schema.

## Limits and pitfalls

- Embedding everything duplicates data needing consistent updates.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
