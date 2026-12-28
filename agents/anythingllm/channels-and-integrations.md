# AnythingLLM — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-28. Not affiliated with AnythingLLM or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Where it lives

A local-first, open-source AI workspace for document chat, retrieval-augmented generation, and agents across desktop, self-hosted, and managed-cloud deployments. Official links are in [sources.md](sources.md).

## Documented surface

- Workspace-scoped document chat with retrieved context and source citations
- Ingestion of PDFs, text, office documents, web content, and other supported document types
- Built-in local LLM engine for compatible GGUF models on CPU or supported GPUs
- Connections to numerous local and cloud LLM providers, including Ollama, LM Studio, OpenAI, and Anthropic
- Configurable embedding models and vector databases, with LanceDB available by default
- Workspace agents for tasks such as web browsing, document work, and tool use
- No-code agent flows, custom agent skills, and Model Context Protocol server support in supported deployments
- Dynamic model routing, user or workspace memories, and cron-scheduled agent tasks
- Multi-user Docker deployment with permissions, custom roles, theming, and white-labeling
- Developer API and an embeddable website chat widget in the Docker deployment

## Integration discipline

- Connect the least-privilege account first; widen only after a week of clean runs.
- Anything not listed above is NOT VERIFIED for AnythingLLM; confirm on official pages before relying on it.
- Keep an export of your data outside AnythingLLM so leaving stays possible.
