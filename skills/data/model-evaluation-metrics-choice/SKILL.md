---
name: model-evaluation-metrics-choice
description: "Use when: Metric choice must match decision cost, not convention."
license: MIT
---

# Model Evaluation Metrics Choice

## When to use

Metric choice must match decision cost, not convention.

## Inputs

Decision context; FP/FN costs; class balance.

## Steps

1. Translate decision costs into metric and threshold
2. Report metric suite: primary plus guardrails
3. Slice metrics by important subgroups
4. Compare against trivial baseline performance
5. Pre-register metric before model comparison

## Output

Metric framework tied to decision costs.

## Quality checks

- Baseline included
- subgroup slices
- pre-registered

## Limits

Optimizing AUC when thresholded decisions matter misleads.
