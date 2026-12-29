# LibreChat — backup upgrade and security patching (prompt)

[LibreChat overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for LibreChat

LibreChat is self-hosted AI assistant platform unifying cloud and local models with agents, MCP tools, memory and multi-user controls. This prompt guide is written for that shape and ties directly to your backup upgrade and security patching work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current backup upgrade and security patching setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. State the goal for backup upgrade and security patching in one sentence, with constraints and a deadline.
2. Prepare the inputs only you know; remove secrets and other people's private data.
3. Run a small first pass with LibreChat and read the result critically.
4. Correct course explicitly: name what to keep and what to change.
5. Save the useful output where you will actually find it again.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: no official hosted plan: installation, updates, backups, TLS and security are the operator's job, and the full stack needs MongoDB plus search/RAG services (Meilisearch, PostgreSQL/pgvector — NOT VERIFIED in this check).

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- No official hosted plan: installation, updates, backups, TLS and security are the operator's job, and the full stack needs MongoDB plus search/RAG services (Meilisearch, PostgreSQL/pgvector — NOT VERIFIED in this check)
- Model usage is billed separately by each provider; a free interface does not mean free inference unless local models are used
- Feature availability varies by provider and model: web search, memory, code execution, voice and image tools each need configuration, keys or a sandbox service
- Vendor claims are documented claims, not independent tests.

## Copy-ready prompt

```text
Help me with backup upgrade and security patching.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
