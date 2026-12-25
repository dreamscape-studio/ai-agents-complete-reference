---
name: confusion-matrix-interpretation
description: "Use when: Classification errors need reading by type and cost."
license: MIT
---

# Confusion Matrix Interpretation

## When to use

Classification errors need reading by type and cost.

## Inputs

Predictions; true labels; cost matrix.

## Steps

1. Compute per-class precision/recall from matrix
2. Price errors with cost matrix; find dominant cost cell
3. Inspect examples of costliest error type
4. Check threshold tradeoffs moving errors between cells
5. Report matrix with counts and rates both

## Output

Error analysis by cost with example inspection.

## Quality checks

- Costliest cell identified
- examples read
- threshold effects shown

## Limits

Accuracy summary hides which errors hurt.
