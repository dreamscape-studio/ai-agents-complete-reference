# LM Studio — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-27. Not affiliated with LM Studio or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Where it lives

Free proprietary desktop app for macOS, Windows and Linux to download, chat with and serve open-weight LLMs locally, plus headless daemon, CLI and SDKs. Official links are in [sources.md](sources.md).

## Documented surface

- Search, download and manage open-weight models from Hugging Face with hardware-fit guidance
- Graphical chat with local models, vision input with compatible models, multi-model comparison
- Chat with local documents entirely offline (built-in RAG)
- Local API server on localhost:1234: OpenAI-compatible, Anthropic-compatible /v1/messages and native REST endpoints
- Tool use / function calling and structured JSON-schema output through APIs and SDKs
- MCP host via mcp.json with per-tool-call confirmation dialogs
- TypeScript plugins and shareable presets/per-model defaults via the LM Studio Hub
- lms CLI for downloading, loading and listing models and managing the server
- llmster headless daemon running the core as a background service without a GUI
- MIT TypeScript and Python SDKs with agentic tool use; parallel requests, continuous batching and speculative decoding

## Integration discipline

- Connect the least-privilege account first; widen only after a week of clean runs.
- Anything not listed above is NOT VERIFIED for LM Studio; confirm on official pages before relying on it.
- Keep an export of your data outside LM Studio so leaving stays possible.
