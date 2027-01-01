# LibreChat — Subscription audit (finance-and-budgeting)

[LibreChat overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for LibreChat

LibreChat is self-hosted AI assistant platform unifying cloud and local models with agents, MCP tools, memory and multi-user controls. This finance-and-budgeting guide is written for that shape and ties directly to your chatgpt import migration work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current chatgpt import migration setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. List every recurring charge with amount, renewal date and owner.
2. Mark each keep, downgrade or cancel based on actual use.
3. Cancel through the provider and keep the confirmation.
4. Re-audit quarterly; subscriptions creep back silently.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: no official hosted plan: installation, updates, backups, TLS and security are the operator's job, and the full stack needs MongoDB plus search/RAG services (Meilisearch, PostgreSQL/pgvector — NOT VERIFIED in this check).

## Evidence of done

- The subscription audit artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- No official hosted plan: installation, updates, backups, TLS and security are the operator's job, and the full stack needs MongoDB plus search/RAG services (Meilisearch, PostgreSQL/pgvector — NOT VERIFIED in this check)
- Model usage is billed separately by each provider; a free interface does not mean free inference unless local models are used
- Feature availability varies by provider and model: web search, memory, code execution, voice and image tools each need configuration, keys or a sandbox service
- Vendor claims are documented claims, not independent tests.
