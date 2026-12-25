---
name: rag-chunking-strategy
description: "Use when: Retrieval quality depends on document chunking choices."
license: MIT
---

# RAG Chunking Strategy

## When to use

Retrieval quality depends on document chunking choices.

## Inputs

Document types; query types; context limits.

## Steps

1. Chunk by semantic structure: headings, sections, tables intact
2. Tune chunk size/overlap by retrieval evaluation
3. Attach metadata: source, section, date for filtering/citation
4. Test retrieval recall on real question set
5. Iterate chunking before blaming embedding model

## Output

Chunking strategy evaluated by retrieval recall.

## Quality checks

- Structure-aware chunks
- recall measured
- metadata attached

## Limits

Fixed character splits sever tables and definitions.
