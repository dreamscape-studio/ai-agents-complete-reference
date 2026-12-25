---
name: pivot-table-design
description: "Use when: Ad-hoc analysis needs pivot structure matching question grain."
license: MIT
---

# Pivot Table Design

## When to use

Ad-hoc analysis needs pivot structure matching question grain.

## Inputs

Source table; questions; measure definitions.

## Steps

1. Confirm source is tidy: one row per observation
2. Choose rows/columns/filters by question structure
3. Set aggregation per measure correctly (sum vs average vs count distinct)
4. Show totals only where meaningful
5. Refresh discipline and source range covering new data

## Output

Pivot design with correct aggregations.

## Quality checks

- Tidy source verified
- aggregation per measure
- range auto-expands

## Limits

Averaging averages in pivots distorts results.
