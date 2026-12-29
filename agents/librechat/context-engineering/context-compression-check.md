# LibreChat — Context compression check (context-engineering)

[LibreChat overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for LibreChat

LibreChat is self-hosted AI assistant platform unifying cloud and local models with agents, MCP tools, memory and multi-user controls. This context-engineering guide is written for that shape and ties directly to your connecting aws bedrock work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current connecting aws bedrock setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Compress a long history and keep the original.
2. Ask five questions whose answers live in the compressed part.
3. Score losses: names, dates, numbers, decisions.
4. Tighten the compression prompt where losses cluster.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: no official hosted plan: installation, updates, backups, TLS and security are the operator's job, and the full stack needs MongoDB plus search/RAG services (Meilisearch, PostgreSQL/pgvector — NOT VERIFIED in this check).

## Evidence of done

- The context compression check artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- No official hosted plan: installation, updates, backups, TLS and security are the operator's job, and the full stack needs MongoDB plus search/RAG services (Meilisearch, PostgreSQL/pgvector — NOT VERIFIED in this check)
- Model usage is billed separately by each provider; a free interface does not mean free inference unless local models are used
- Feature availability varies by provider and model: web search, memory, code execution, voice and image tools each need configuration, keys or a sandbox service
- Vendor claims are documented claims, not independent tests.
