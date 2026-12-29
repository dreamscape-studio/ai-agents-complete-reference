# LibreChat — getting started

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-29. Not affiliated with LibreChat or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## A safe first week

1. Day 1: set up from the official link in [sources.md](sources.md); keep the install local or self-hosted, bind any API to localhost or your own authenticated proxy, and harden any optional cloud account (strong password, two-factor where offered).
2. Day 2: one low-stakes real task from the [skills](skills/README.md) index; check the output against your records.
3. Day 3: test context and correction within a session: give it a fact, then correct it and confirm the correction is used; note what does not persist between sessions.
4. Day 4: test export and deletion paths before you depend on them.
5. Day 5: run the [benchmarks](benchmarks/README.md) scorecard on your first tasks.
6. Day 6: set approval rules in writing: spending, sending, deleting always wait for your yes.
7. Day 7: decide keep, adjust or leave from evidence, not enthusiasm.

## Honest limits to plan around

- No official hosted plan: installation, updates, backups, TLS and security are the operator's job, and the full stack needs MongoDB plus search/RAG services (Meilisearch, PostgreSQL/pgvector — NOT VERIFIED in this check)
- Model usage is billed separately by each provider; a free interface does not mean free inference unless local models are used
- Feature availability varies by provider and model: web search, memory, code execution, voice and image tools each need configuration, keys or a sandbox service
- Several newer capabilities (agent channels, scheduled/event-driven chats) were reported as beta — NOT VERIFIED as stable in this check
- Enterprise/support pricing is not transparently published — NOT VERIFIED; do not quote a per-seat price
