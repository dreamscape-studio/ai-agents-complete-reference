---
name: sql-window-functions-reporting
description: "Use when: Reports need rankings and running totals without self-joins."
license: MIT
---

# SQL Window Functions Reporting

Category: languages

## When to use

Reports need rankings and running totals without self-joins. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Schema
- Partition keys
- Ordering columns

## Steps

1. Use ROW_NUMBER, RANK and DENSE_RANK with explicit PARTITION BY.
2. Frame running sums with ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW.
3. Use LAG/LEAD for period-over-period deltas instead of joins.
4. Filter window results in outer query or CTE, never WHERE.
5. Check index support for partition plus order columns.
6. Test ties and NULL ordering explicitly per database dialect.

## Outputs

- Window-function report verified on tie cases.

## Limits and pitfalls

- Default RANGE frame includes peers; surprise totals with duplicate keys.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
