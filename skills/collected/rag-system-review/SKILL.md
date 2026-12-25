---
name: rag-system-review
description: "Review a retrieval-augmented generation system from corpus provenance to grounded, cited answers."
license: Apache-2.0
---

# Rag System Review

- Source: Scandium-Labs/ASSAI-Agent-Skills (skills/rag-system-review)
- Author: Scandium Labs
- Licence: Apache-2.0
- Source URL: https://github.com/Scandium-Labs/ASSAI-Agent-Skills/blob/HEAD/skills/rag-system-review/SKILL.md
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references, templates, or scripts (not copied here).

## When to use

Reviewing RAG pipeline design, retrieval quality, grounding, citations, or architecture. Not building a retrieval engine or general app security audit.

## Inputs

Corpus metadata, ingestion/parsing and chunking config, embedding/index details, retrieval traces, access-control model, and evaluation sets.

## Steps

1. Trace corpus to answer: provenance, ingestion/parsing, chunking, embeddings, indexing, retrieval, reranking, query rewriting, grounding, and citation-to-source verification.
2. Check freshness, per-user/per-tenant access filtering at retrieval (not only at display), deletion behaviour, and how retrieved content is treated as untrusted data (prompt injection via documents).
3. Measure retrieval, grounding, freshness, isolation, and evaluation evidence separately; retrieval success is not grounding, and a good answer does not prove citations support it.
4. Pre-register evaluation queries including no-answer controls, with denominators for recall/precision.
5. Mark checks UNKNOWN when corpus/index metadata is unavailable; offer a tabletop review rather than inventing results.

## Outputs

Bounded findings plus an evaluation plan; not a certification.

## Limits and pitfalls

Do not approve a system, invent evaluation results, or claim citations always support claims.
