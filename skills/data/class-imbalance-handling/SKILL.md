---
name: class-imbalance-handling
description: "Use when: Rare positive class makes accuracy meaningless and models lazy."
license: MIT
---

# Class Imbalance Handling

## When to use

Rare positive class makes accuracy meaningless and models lazy.

## Inputs

Class rates; cost of FP/FN; model options.

## Steps

1. Set metric by cost: PR-AUC, recall at precision, etc.
2. Try class weights before resampling tricks
3. If resampling, apply inside training folds only
4. Tune decision threshold on validation by cost
5. Report confusion matrix at chosen threshold

## Output

Imbalance strategy with cost-based threshold.

## Quality checks

- Metric cost-based
- resampling fold-safe
- threshold tuned

## Limits

SMOTE before splitting leaks synthetic neighbors into test.
