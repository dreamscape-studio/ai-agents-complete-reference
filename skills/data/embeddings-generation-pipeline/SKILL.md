---
name: embeddings-generation-pipeline
description: "Use when: Text/items need embeddings for search/recommendation features."
license: MIT
---

# Embeddings Generation Pipeline

## When to use

Text/items need embeddings for search/recommendation features.

## Inputs

Corpus; model options; refresh cadence.

## Steps

1. Choose embedding model by domain/language fit and license
2. Chunk/normalize inputs consistently
3. Batch generation with checkpointing and version tags
4. Store vectors with model version metadata
5. Evaluate downstream task, not embedding vibes

## Output

Embedding pipeline versioned with downstream evaluation.

## Quality checks

- Model version tagged
- downstream evaluated
- refresh planned

## Limits

Mixing embeddings from two models in one index breaks similarity.
