---
name: data-analysis
description: Analyze data files or exports into reconciled numbers with stated denominators and reproducible steps. Use for spreadsheets, logs, and metrics questions.
license: MIT
---

# Data Analysis

## When to use
Spending, sales, usage, survey, or log data; any "how much / how many" question.

## Steps
1. Inspect the raw data first: rows, columns, date range, missing or duplicated records.
2. Reconcile totals against an independent sum before interpreting anything.
3. State every denominator: percentages of what, over which period, excluding what.
4. Keep the transformation reproducible: a script or formula the user can rerun, not hand-edited numbers.
5. Separate measured fact from inference; label estimates as estimates with their basis.
6. Present the answer first, then the table, then caveats and data-quality issues found.

## Outputs
Answer with numbers and denominators, supporting table, reproducible script/formulas, caveats.

## Limits
Garbage in stays garbage: name data gaps instead of smoothing over them. Correlation in the data is not a cause.

## Example
Monthly spending export → duplicates removed with count stated, category totals reconciled to the bank total, top changes with denominators.
