---
name: label-quality-audit
description: "Use when: Training labels contain errors capping model quality."
license: MIT
---

# Label Quality Audit

## When to use

Training labels contain errors capping model quality.

## Inputs

Labeled data; labeling process; class definitions.

## Steps

1. Sample labels for independent re-annotation
2. Measure inter-annotator agreement
3. Find systematic confusion pairs between classes
4. Fix guidelines where disagreement concentrates
5. Relabel or drop confirmed errors; version dataset

## Output

Label audit with agreement metrics and guideline fixes.

## Quality checks

- Agreement measured
- confusion pairs named
- dataset versioned

## Limits

More data with same label noise does not raise ceiling.
