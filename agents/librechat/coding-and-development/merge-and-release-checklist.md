# LibreChat — Merge and release checklist (coding-and-development)

[LibreChat overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for LibreChat

LibreChat is self-hosted AI assistant platform unifying cloud and local models with agents, MCP tools, memory and multi-user controls. This coding-and-development guide is written for that shape and ties directly to your connecting ollama local models work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current connecting ollama local models setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Confirm review approval, green CI and no unresolved comments.
2. Check version bump, changelog entry and migration notes are present.
3. Verify no secrets, debug flags or licence-incompatible code slipped in.
4. Tag the release and keep a rollback path ready before announcing.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: no official hosted plan: installation, updates, backups, TLS and security are the operator's job, and the full stack needs MongoDB plus search/RAG services (Meilisearch, PostgreSQL/pgvector — NOT VERIFIED in this check).

## Evidence of done

- The merge and release checklist artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- No official hosted plan: installation, updates, backups, TLS and security are the operator's job, and the full stack needs MongoDB plus search/RAG services (Meilisearch, PostgreSQL/pgvector — NOT VERIFIED in this check)
- Model usage is billed separately by each provider; a free interface does not mean free inference unless local models are used
- Feature availability varies by provider and model: web search, memory, code execution, voice and image tools each need configuration, keys or a sandbox service
- Vendor claims are documented claims, not independent tests.
