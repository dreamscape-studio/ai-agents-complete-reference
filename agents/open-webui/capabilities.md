# Open WebUI — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-29. Not affiliated with Open WebUI or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Documented capabilities

| Capability | Verify |
|---|---|
| Self-hosted web chat interface connecting Ollama, OpenAI, Anthropic and any OpenAI-compatible endpoint in one workspace | Verify with one low-stakes real task and compare against your own records |
| Knowledge bases and RAG over uploaded documents with hybrid BM25 plus vector search, reranking and a choice of vector databases (vector database count version-dependent — NOT VERIFIED) | Check the approval gate before anything sends, spends or deletes |
| Web search with citations during conversations, using configured search providers | Test export and deletion before depending on this |
| Built-in tools the model can call, MCP servers, OpenAPI tool servers, sub-agents, timers and automations for delegated and scheduled work | Confirm current limits on the official page; pricing and caps change quietly |
| Custom models, system prompts, parameters, router models, and Python functions (pipes, filters, actions) to extend behaviour | Keep secrets and other people's private data out of the first test |
| Voice input and output, voice/video calls, vision, image generation/editing and video generation with configured providers | Measure time and corrections, not just whether it answered |
| Notes, Channels and shared collaboration spaces alongside chat, with conversation history, organisation and search | Re-check after updates; documented behaviour can drift |
| Multi-user administration: roles, groups, granular RBAC permissions, SSO/OIDC, SAML, LDAP and SCIM provisioning in the free edition | Name the evidence that proves it worked before you start |
| Open Terminal: a sandboxed computer per person/chat/model on your own servers for commands, files and coding agents (enterprise Terminals offering; exact edition split NOT VERIFIED) | Try the failure case once: missing input, wrong name, tight deadline |
| Analytics and model evaluation, audit logs and instance settings for administrators | Save the output where you will find it again, dated |

## How to delegate well

1. **Goal in one sentence.** Name the outcome, not the steps.
2. **Constraints.** Date window, budget ceiling, what must never happen without your yes.
3. **Evidence.** Say what proof closes the task: a file, a log, a confirmation.
4. **Review.** Check names, dates and numbers against your own records.

## Honest limits

- Not OSI open source since v0.6.6: the branding clause restricts rebranding above 50 users without an enterprise licence; do not describe it as plain BSD-3 or MIT
- Enterprise pricing is not published (custom quote) — NOT VERIFIED; budget holders must contact the vendor
- It is a large web application you must patch, back up and secure yourself; frequent releases and security advisories mean upgrade discipline is required
- Quality depends entirely on connected models and providers; cloud API keys mean prompts leave your server and per-token bills apply
- Advanced features (web search, voice, image/video, terminals) need extra providers, containers or configuration and may not work in a minimal install
