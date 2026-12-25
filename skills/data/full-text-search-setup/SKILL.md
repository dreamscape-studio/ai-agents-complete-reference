---
name: full-text-search-setup
description: "Use when: Keyword search needs relevance, not LIKE scans."
license: MIT
---

# Full Text Search Setup

## When to use

Keyword search needs relevance, not LIKE scans.

## Inputs

Corpus; languages; query patterns; freshness needs.

## Steps

1. Choose analyzer per language: stemming, stopwords, synonyms
2. Weight fields: title over body over tags
3. Design indexing pipeline with update/delete propagation
4. Evaluate relevance on judged query set
5. Tune ranking; monitor zero-result queries

## Output

Search index with relevance evaluation.

## Quality checks

- Judged queries scored
- zero-result monitored
- updates propagate

## Limits

LIKE percent scans neither rank nor scale.
