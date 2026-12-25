---
name: aggregation-grain-design
description: "Use when: Aggregations double-count or lose detail due to grain confusion."
license: MIT
---

# Aggregation Grain Design

## When to use

Aggregations double-count or lose detail due to grain confusion.

## Inputs

Source grain; reporting needs; join paths.

## Steps

1. State grain of every table in one sentence
2. Check join fan-out before aggregating measures
3. Pre-aggregate to common grain before joining facts
4. Define additive vs non-additive measures (ratios, distinct counts)
5. Test totals against source at each step

## Output

Grain documentation with fan-out-safe aggregations.

## Quality checks

- Fan-out checked
- non-additives flagged
- totals reconcile

## Limits

Summing after a one-to-many join double-counts silently.
