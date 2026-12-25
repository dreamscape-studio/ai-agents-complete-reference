---
name: window-function-design
description: "Use when: Running totals/rankings need window functions, not self-joins."
license: MIT
---

# Window Function Design

## When to use

Running totals/rankings need window functions, not self-joins.

## Inputs

Table grain; ordering; frame requirements.

## Steps

1. Define partition and order explicitly; add tiebreaker
2. Choose frame: rows vs range, bounded vs unbounded
3. Use ranking variants correctly: row_number vs rank vs dense_rank
4. Test boundary rows: first, ties, partition edges
5. Compare against brute-force on small sample

## Output

Window query verified against brute force.

## Quality checks

- Frame explicit
- ties handled
- sample-verified

## Limits

Default frame surprises when order has duplicates.
