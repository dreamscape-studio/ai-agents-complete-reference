---
name: nlp-text-classification-baseline
description: "Use when: Text classification project needs strong baseline first."
license: MIT
---

# Nlp Text Classification Baseline

Category: ml-data

## When to use

Text classification project needs strong baseline first. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Labelled data size
- Classes
- Language

## Steps

1. Start TF-IDF plus logistic regression baseline.
2. Handle class imbalance with weights and stratified splits.
3. Inspect top coefficients per class for sanity and leakage.
4. Error analysis on confusion matrix pairs.
5. Try transformer fine-tune only if baseline insufficient.
6. Calibrate probabilities if thresholds drive decisions.

## Outputs

- Baseline with error analysis before deep models.

## Limits and pitfalls

- Transformers on tiny data overfit where linear models win.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
