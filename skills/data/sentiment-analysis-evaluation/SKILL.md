---
name: sentiment-analysis-evaluation
description: "Use when: Text sentiment tooling needs accuracy check on domain language."
license: MIT
---

# Sentiment Analysis Evaluation

## When to use

Text sentiment tooling needs accuracy check on domain language.

## Inputs

Labeled sample from own domain; tool options.

## Steps

1. Label representative sample incl. sarcasm/domain slang
2. Evaluate per-class precision/recall, not accuracy alone
3. Compare lexicon vs model approaches on same sample
4. Decide threshold for human review of low confidence
5. Monitor drift as language/products change

## Output

Sentiment evaluation on domain-labeled data.

## Quality checks

- Per-class metrics
- domain sample
- review threshold set

## Limits

Vendor accuracy on movie reviews says nothing about support tickets.
