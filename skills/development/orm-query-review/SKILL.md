---
name: orm-query-review
description: "Use when: ORM generates slow or excessive queries invisibly."
license: MIT
---

# ORM Query Review

## When to use

ORM generates slow or excessive queries invisibly.

## Inputs

Query logs; models; endpoint profiles.

## Steps

1. Enable query logging; count queries per request
2. Find N+1 patterns; add eager loading selectively
3. Check generated SQL for missing indexes or full scans
4. Replace ORM with raw SQL only where measured necessary
5. Add query-count assertions in tests for hot endpoints

## Output

Query review with counts before/after.

## Quality checks

- N+1 eliminated on hot paths
- generated SQL inspected
- assertions added

## Limits

Eager-loading everything trades N+1 for memory blowup.
