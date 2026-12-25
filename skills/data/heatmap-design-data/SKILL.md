---
name: heatmap-design-data
description: "Use when: Matrix data needs heatmap with readable scales and ordering."
license: MIT
---

# Heatmap Design Data

## When to use

Matrix data needs heatmap with readable scales and ordering.

## Inputs

Matrix data; row/col ordering options; value range.

## Steps

1. Order rows/cols by clustering or meaningful sequence
2. Choose diverging vs sequential scale by data sign
3. Annotate values only if cells large enough
4. Cap outliers in scale with note
5. Provide exact values on hover/table alternative

## Output

Heatmap with ordered axes and honest scale.

## Quality checks

- Ordering meaningful
- scale type matches sign
- outliers noted

## Limits

Rainbow scales hide gradients and fail color-blind readers.
