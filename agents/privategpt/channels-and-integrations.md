# PrivateGPT — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2027-01-01. Not affiliated with PrivateGPT or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Where it lives

Open-source private AI API layer for local models: document ingestion, retrieval with citations (RAG), tools, MCP connectors and database/CSV access behind a Claude-style messages API — a developer backend, not a general-purpose assistant. Official links are in [sources.md](sources.md).

## Documented surface

- Claude-style messages API with streaming, async operation and token counting
- File and artifact ingestion, including PDF and document parsing for retrieval
- Retrieval with citations and agentic RAG over your private documents
- Built-in tools mirroring the Claude API: web search, web fetch and code execution
- Custom tools and MCP connectors, including remote MCP servers
- Structured access to databases and CSV/tabular data, including text-to-SQL style querying
- Embeddings and orchestration against your own OpenAI-compatible inference server
- Skills support (basic, per the project's own compatibility table)
- Token-based API authentication for the local deployment
- Built-in workbench UI at /ui for testing ingestion, retrieval, tools and requests

## Integration discipline

- Connect the least-privilege account first; widen only after a week of clean runs.
- Anything not listed above is NOT VERIFIED for PrivateGPT; confirm on official pages before relying on it.
- Keep an export of your data outside PrivateGPT so leaving stays possible.
