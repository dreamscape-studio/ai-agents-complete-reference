---
name: vector-search-setup
description: "Use when: Semantic search over embeddings needs index and quality evaluation."
license: MIT
---

# Vector Search Setup

## When to use

Semantic search over embeddings needs index and quality evaluation.

## Inputs

Corpus; embedding model; query types; latency needs.

## Steps

1. Chunk documents by semantic units; keep metadata for filtering
2. Choose index type by size/recall/latency tradeoff
3. Combine vector with keyword hybrid where exact terms matter
4. Evaluate recall on labeled query set
5. Plan re-embedding on model change

## Output

Vector search with recall evaluation and re-embed plan.

## Quality checks

- Recall measured
- hybrid considered
- model-change plan ready

## Limits

Embedding model change without re-indexing mixes vector spaces.
