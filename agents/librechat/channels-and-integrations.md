# LibreChat — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-29. Not affiliated with LibreChat or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Where it lives

Self-hosted AI assistant platform unifying cloud and local models with agents, MCP tools, memory and multi-user controls. Official links are in [sources.md](sources.md).

## Documented surface

- Unified chat workspace across OpenAI, Anthropic, Google, AWS Bedrock, Azure OpenAI, xAI, DeepSeek, Mistral, OpenRouter, Groq, Perplexity, Cohere and local runtimes such as Ollama, llama.cpp, vLLM and Apple MLX
- Agent Builder: saved agents with a chosen model, fixed instructions, files, tools, reusable skills, subagents/handoffs and tool-approval controls
- MCP server support and custom Actions turning web APIs into agent tools, with deferred tool discovery
- File search (RAG) with citations over uploaded documents, plus file context attached to agent instructions
- Web search with cited sources using a configured search provider and API keys
- Code interpreter / run-code capability in a self-hosted sandbox for calculations, data analysis and file/chart creation
- Artifacts: interactive apps, diagrams and documents rendered in a side panel from conversations
- Memory: agents can remember, update or forget details from chats where enabled by the administrator
- Projects, scheduled chats, agent channels (including Slack integration reported in beta) and GitHub/Linear event-driven agent work — beta status NOT VERIFIED for each
- Multimodal chat with voice and image generation where the connected provider/model supports it

## Integration discipline

- Connect the least-privilege account first; widen only after a week of clean runs.
- Anything not listed above is NOT VERIFIED for LibreChat; confirm on official pages before relying on it.
- Keep an export of your data outside LibreChat so leaving stays possible.
