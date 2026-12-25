---
name: keyword-extraction-pipeline
description: "Use when: Documents need keywords for tagging/search enrichment."
license: MIT
---

# Keyword Extraction Pipeline

## When to use

Documents need keywords for tagging/search enrichment.

## Inputs

Corpus; vocabulary control; quality bar.

## Steps

1. Compare statistical (TF-IDF/RAKE) vs embedding approaches
2. Normalize variants to controlled vocabulary where exists
3. Evaluate against human-tagged sample
4. Set per-document keyword count by usefulness
5. Review extracted terms for sensitive/odd artifacts

## Output

Keyword pipeline evaluated against human tags.

## Quality checks

- Human benchmark used
- vocabulary normalized
- artifacts reviewed

## Limits

Keywords nobody evaluates pollute search facets.
