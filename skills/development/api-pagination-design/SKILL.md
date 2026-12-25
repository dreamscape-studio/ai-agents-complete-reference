---
name: api-pagination-design
description: "Use when: List endpoints need stable paging over changing data."
license: MIT
---

# API Pagination Design

## When to use

List endpoints need stable paging over changing data.

## Inputs

Data size/growth; sort keys; client UX needs.

## Steps

1. Choose cursor vs offset by data mutability and jump-to-page needs
2. Make sort total with unique tiebreaker
3. Encode cursor opaquely; validate tampering
4. Return has-next and total only if cheap and needed
5. Test paging while rows are inserted/deleted

## Output

Stable pagination spec with mutation tests.

## Quality checks

- No duplicates/skips under mutation
- cursor validated
- sort total

## Limits

Offset paging over live data skips and repeats rows.
