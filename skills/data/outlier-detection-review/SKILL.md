---
name: outlier-detection-review
description: "Use when: Extreme values may be errors or the most important signal."
license: MIT
---

# Outlier Detection Review

## When to use

Extreme values may be errors or the most important signal.

## Inputs

Numeric columns; domain ranges; downstream use.

## Steps

1. Plot distributions; separate impossible from merely extreme
2. Apply robust methods (IQR/MAD) over mean/std for skewed data
3. Trace top outliers to source records for verdict
4. Decide per class: fix, cap, keep, or segment separately
5. Document thresholds so reruns are deterministic

## Output

Outlier verdicts per class with documented thresholds.

## Quality checks

- Impossible vs extreme separated
- source-traced
- thresholds recorded

## Limits

Deleting outliers because they are inconvenient deletes signal.
