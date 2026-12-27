# LM Studio — safety and privacy

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-27. Not affiliated with LM Studio or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Trust boundary

- No passwords, one-time codes, card numbers or identity documents in chat or connected tools.
- Other people's private data stays out unless they consented.
- Spending, sending in your name, deleting data or changing accounts waits for your explicit yes; silence is not approval.
- Keep your own export/backup so leaving LM Studio never means losing your data.

## Documented limits that affect safety

- Proprietary app: GUI and llmster runtime are closed-source; only CLI, SDKs and MLX engine are MIT
- Hardware-bound quality and speed: small local models are far weaker than frontier cloud models at tool calling and long-context reasoning
- macOS requires Apple Silicon; Windows needs AVX2 with 16GB+ RAM recommended; Linux ships as AppImage
- A model runner/workbench, not a full autonomous agent by itself; untrusted MCP servers can run arbitrary code
- No built-in cloud fallback in the core app; hosted models, web search and team features need the separate Bionic app and paid tiers
