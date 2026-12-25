---
name: database-migration-review
description: "Use when: Schema migration must not lock tables or lose data in production."
license: MIT
---

# Database Migration Review

## When to use

Schema migration must not lock tables or lose data in production.

## Inputs

Migration script; table sizes; DB engine/version; deploy order.

## Steps

1. Check lock duration and table-rewrite behavior per statement
2. Verify backward compatibility with currently deployed code
3. Require expand-contract for renames/type changes
4. Test migration on production-size copy; time it
5. Write and test down-migration or explicit irreversibility note

## Output

Reviewed migration with timing and compatibility evidence.

## Quality checks

- Lock/rewrite assessed
- old code compatible
- timed on realistic data

## Limits

Migration tested on empty dev DB proves nothing about production.
