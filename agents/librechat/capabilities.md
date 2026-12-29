# LibreChat — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-29. Not affiliated with LibreChat or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Documented capabilities

| Capability | Verify |
|---|---|
| Unified chat workspace across OpenAI, Anthropic, Google, AWS Bedrock, Azure OpenAI, xAI, DeepSeek, Mistral, OpenRouter, Groq, Perplexity, Cohere and local runtimes such as Ollama, llama.cpp, vLLM and Apple MLX | Verify with one low-stakes real task and compare against your own records |
| Agent Builder: saved agents with a chosen model, fixed instructions, files, tools, reusable skills, subagents/handoffs and tool-approval controls | Check the approval gate before anything sends, spends or deletes |
| MCP server support and custom Actions turning web APIs into agent tools, with deferred tool discovery | Test export and deletion before depending on this |
| File search (RAG) with citations over uploaded documents, plus file context attached to agent instructions | Confirm current limits on the official page; pricing and caps change quietly |
| Web search with cited sources using a configured search provider and API keys | Keep secrets and other people's private data out of the first test |
| Code interpreter / run-code capability in a self-hosted sandbox for calculations, data analysis and file/chart creation | Measure time and corrections, not just whether it answered |
| Artifacts: interactive apps, diagrams and documents rendered in a side panel from conversations | Re-check after updates; documented behaviour can drift |
| Memory: agents can remember, update or forget details from chats where enabled by the administrator | Name the evidence that proves it worked before you start |
| Projects, scheduled chats, agent channels (including Slack integration reported in beta) and GitHub/Linear event-driven agent work — beta status NOT VERIFIED for each | Try the failure case once: missing input, wrong name, tight deadline |
| Multimodal chat with voice and image generation where the connected provider/model supports it | Save the output where you will find it again, dated |

## How to delegate well

1. **Goal in one sentence.** Name the outcome, not the steps.
2. **Constraints.** Date window, budget ceiling, what must never happen without your yes.
3. **Evidence.** Say what proof closes the task: a file, a log, a confirmation.
4. **Review.** Check names, dates and numbers against your own records.

## Honest limits

- No official hosted plan: installation, updates, backups, TLS and security are the operator's job, and the full stack needs MongoDB plus search/RAG services (Meilisearch, PostgreSQL/pgvector — NOT VERIFIED in this check)
- Model usage is billed separately by each provider; a free interface does not mean free inference unless local models are used
- Feature availability varies by provider and model: web search, memory, code execution, voice and image tools each need configuration, keys or a sandbox service
- Several newer capabilities (agent channels, scheduled/event-driven chats) were reported as beta — NOT VERIFIED as stable in this check
- Enterprise/support pricing is not transparently published — NOT VERIFIED; do not quote a per-seat price
