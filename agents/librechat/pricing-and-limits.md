# LibreChat — pricing and limits

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-29. Not affiliated with LibreChat or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Pricing snapshot, 2026-12-29

- Self-hosted software: $0 — free and MIT-licensed, no subscription for the application itself
- No standard hosted plan: you run it yourself and pay for hosting/infrastructure plus each model provider through your own API keys, or use local models at hardware cost only
- Enterprise/support: no paid enterprise edition, support plan or per-seat tariff published as of 2026-12-29 — NOT VERIFIED that any exists; do not budget for one
- Code Interpreter: formerly a paid hosted API; discontinuation announced 2025-11-04 targeting 2026-05-01, new subscriptions closed by December 2026 — use the self-hosted Apache-2.0 sandbox

Prices are a dated snapshot from official/public sources; confirm at checkout or on the official site before paying. NOT VERIFIED where marked.

## Documented limits

- No official hosted plan: installation, updates, backups, TLS and security are the operator's job, and the full stack needs MongoDB plus search/RAG services (Meilisearch, PostgreSQL/pgvector — NOT VERIFIED in this check)
- Model usage is billed separately by each provider; a free interface does not mean free inference unless local models are used
- Feature availability varies by provider and model: web search, memory, code execution, voice and image tools each need configuration, keys or a sandbox service
- Several newer capabilities (agent channels, scheduled/event-driven chats) were reported as beta — NOT VERIFIED as stable in this check
- Enterprise/support pricing is not transparently published — NOT VERIFIED; do not quote a per-seat price

## Cost discipline

- Decide your monthly ceiling before heavy use, not after the bill.
- Test with low-stakes tasks while you learn what LibreChat actually costs you in money, time and corrections.
- Re-check pricing monthly; agent pricing changes quietly and often.
