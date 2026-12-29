# Open WebUI — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-29. Not affiliated with Open WebUI or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Where it lives

Self-hosted AI assistant platform and chat interface for local and cloud models, with knowledge bases, tools and multi-user controls. Official links are in [sources.md](sources.md).

## Documented surface

- Self-hosted web chat interface connecting Ollama, OpenAI, Anthropic and any OpenAI-compatible endpoint in one workspace
- Knowledge bases and RAG over uploaded documents with hybrid BM25 plus vector search, reranking and a choice of vector databases (vector database count version-dependent — NOT VERIFIED)
- Web search with citations during conversations, using configured search providers
- Built-in tools the model can call, MCP servers, OpenAPI tool servers, sub-agents, timers and automations for delegated and scheduled work
- Custom models, system prompts, parameters, router models, and Python functions (pipes, filters, actions) to extend behaviour
- Voice input and output, voice/video calls, vision, image generation/editing and video generation with configured providers
- Notes, Channels and shared collaboration spaces alongside chat, with conversation history, organisation and search
- Multi-user administration: roles, groups, granular RBAC permissions, SSO/OIDC, SAML, LDAP and SCIM provisioning in the free edition
- Open Terminal: a sandboxed computer per person/chat/model on your own servers for commands, files and coding agents (enterprise Terminals offering; exact edition split NOT VERIFIED)
- Analytics and model evaluation, audit logs and instance settings for administrators

## Integration discipline

- Connect the least-privilege account first; widen only after a week of clean runs.
- Anything not listed above is NOT VERIFIED for Open WebUI; confirm on official pages before relying on it.
- Keep an export of your data outside Open WebUI so leaving stays possible.
