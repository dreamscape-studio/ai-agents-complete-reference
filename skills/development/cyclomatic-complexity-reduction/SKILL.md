---
name: cyclomatic-complexity-reduction
description: "Use when: Branch count makes paths impossible to enumerate or test."
license: MIT
---

# Cyclomatic Complexity Reduction

## When to use

Branch count makes paths impossible to enumerate or test.

## Inputs

Function; branch coverage; encoded business rules.

## Steps

1. Count decision points; find nested conditionals encoding a lookup
2. Replace rule chains with tables/maps/polymorphism where data-like
3. Flatten happy path with guard clauses
4. Extract rule groups into named predicates with tests
5. Re-measure complexity and branch coverage

## Output

Flatter function; rules as data or predicates.

## Quality checks

- Metric dropped measurably
- every branch tested or justified
- no rule changed

## Limits

Do not hide branches in clever expressions to chase the metric.
