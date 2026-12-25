---
name: fuzzy-duplicate-detection
description: "Use when: Near-duplicates with typos/variants evade exact matching."
license: MIT
---

# Fuzzy Duplicate Detection

## When to use

Near-duplicates with typos/variants evade exact matching.

## Inputs

Entity records; blocking fields; labeled pairs if any.

## Steps

1. Block candidates by cheap keys (postal, phonetic, token)
2. Score pairs with string similarity on multiple fields
3. Set thresholds from labeled sample precision/recall
4. Route borderline pairs to human review queue
5. Measure review queue size vs auto-merge accuracy

## Output

Fuzzy matching with tuned thresholds and review queue.

## Quality checks

- Precision/recall estimated
- borderline reviewed
- blocking keeps pairs tractable

## Limits

Single similarity threshold on one field merges strangers.
