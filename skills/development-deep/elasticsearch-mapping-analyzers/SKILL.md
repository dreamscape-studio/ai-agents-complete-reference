---
name: elasticsearch-mapping-analyzers
description: "Use when: Elasticsearch search relevance poor or mappings explode."
license: MIT
---

# Elasticsearch Mapping Analyzers

Category: databases

## When to use

Elasticsearch search relevance poor or mappings explode. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Fields
- Languages
- Query types

## Steps

1. Define explicit mappings; disable dynamic mapping in production.
2. Choose analyzers per language with stemming and stopwords.
3. Add keyword subfields for exact filtering and aggregations.
4. Use alias-based reindexing for mapping changes without downtime.
5. Tune relevance with function_score and test query sets.
6. Monitor shard sizes; aim tens of GB per shard.

## Outputs

- Search index with controlled mappings and relevance tests.

## Limits and pitfalls

- Mapping changes require reindex; plan aliases from day one.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
