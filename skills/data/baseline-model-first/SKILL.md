---
name: baseline-model-first
description: "Use when: Complex model proposed before simple baseline exists."
license: MIT
---

# Baseline Model First

## When to use

Complex model proposed before simple baseline exists.

## Inputs

Task; data; evaluation metric.

## Steps

1. Build dumb baseline: majority, mean, last-value, simple rules
2. Add simple model: logistic/linear/small tree
3. Record baseline metrics as bar to beat
4. Analyze baseline errors for feature ideas
5. Only then justify complexity by measured gain

## Output

Baselines with error analysis.

## Quality checks

- Dumb and simple baselines recorded
- complexity justified by gain

## Limits

Complex model without baseline cannot prove value.
