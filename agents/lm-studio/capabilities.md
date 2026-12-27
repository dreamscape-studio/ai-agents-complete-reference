# LM Studio — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-27. Not affiliated with LM Studio or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Documented capabilities

| Search, download and manage open-weight models from Hugging Face with hardware-fit guidance | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Graphical chat with local models, vision input with compatible models, multi-model comparison | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Chat with local documents entirely offline (built-in RAG) | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Local API server on localhost:1234: OpenAI-compatible, Anthropic-compatible /v1/messages and native REST endpoints | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Tool use / function calling and structured JSON-schema output through APIs and SDKs | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| MCP host via mcp.json with per-tool-call confirmation dialogs | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| TypeScript plugins and shareable presets/per-model defaults via the LM Studio Hub | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| lms CLI for downloading, loading and listing models and managing the server | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| llmster headless daemon running the core as a background service without a GUI | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| MIT TypeScript and Python SDKs with agentic tool use; parallel requests, continuous batching and speculative decoding | State the goal, the deadline, the approval limit, and what evidence proves it is done |

## How to delegate well

1. **Goal in one sentence.** Name the outcome, not the steps.
2. **Constraints.** Date window, budget ceiling, what must never happen without your yes.
3. **Evidence.** Say what proof closes the task: a file, a log, a confirmation.
4. **Review.** Check names, dates and numbers against your own records.

## Honest limits

- Proprietary app: GUI and llmster runtime are closed-source; only CLI, SDKs and MLX engine are MIT
- Hardware-bound quality and speed: small local models are far weaker than frontier cloud models at tool calling and long-context reasoning
- macOS requires Apple Silicon; Windows needs AVX2 with 16GB+ RAM recommended; Linux ships as AppImage
- A model runner/workbench, not a full autonomous agent by itself; untrusted MCP servers can run arbitrary code
- No built-in cloud fallback in the core app; hosted models, web search and team features need the separate Bionic app and paid tiers
