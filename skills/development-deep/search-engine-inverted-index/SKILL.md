---
name: search-engine-inverted-index
description: "Use when: Building search over document corpus from scratch."
license: MIT
---

# Search Engine Inverted Index

Category: systems

## When to use

Building search over document corpus from scratch. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Corpus size
- Query types
- Ranking needs

## Steps

1. Tokenise with language-aware analyser pipeline.
2. Build inverted index with positions for phrase queries.
3. Rank BM25 with field boosts for title vs body.
4. Incremental indexing with segment merging like Lucene.
5. Faceting via doc values aggregation.
6. Evaluate relevance with judged query set and nDCG.

## Outputs

- Search engine with measured relevance.

## Limits and pitfalls

- Relevance tuning needs real queries; synthetic tests mislead.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
