---
name: llm-rag-retrieval-tuning
description: "Use when: RAG answers miss relevant documents or hallucinate."
license: MIT
---

# LLM Rag Retrieval Tuning

Category: ml-data

## When to use

RAG answers miss relevant documents or hallucinate. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Corpus
- Embedding model
- Chunking
- Eval questions

## Steps

1. Chunk by structure with overlap; keep metadata filters.
2. Hybrid search BM25 plus vector with reciprocal rank fusion.
3. Rerank top candidates with cross-encoder before generation.
4. Build eval set of questions with known source passages.
5. Measure recall@k separately from answer quality.
6. Cite sources and refuse when retrieval confidence low.

## Outputs

- RAG pipeline with retrieval metrics and citations.

## Limits and pitfalls

- Bigger context windows do not fix poor retrieval.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
