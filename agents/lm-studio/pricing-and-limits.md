# LM Studio — pricing and limits

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-27. Not affiliated with LM Studio or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Pricing snapshot, 2026-12-27

- LM Studio app + llmster (local): $0, free for personal and work use since 2025-07-08; you supply the hardware
- Bionic Free: $0/month, local models, offline voice transcription, LM Link up to 5 devices, limited web search
- Bionic+: $20/month, US-hosted open-weight cloud models, web search and page extraction, LM Link up to 20 devices
- Pro: $100/month, 5x usage limits, LM Link up to 100 devices, frontier-model usage; Teams/Enterprise exact price NOT VERIFIED

Prices are a dated snapshot from official/public sources; confirm at checkout or on the official site before paying. NOT VERIFIED where marked.

## Documented limits

- Proprietary app: GUI and llmster runtime are closed-source; only CLI, SDKs and MLX engine are MIT
- Hardware-bound quality and speed: small local models are far weaker than frontier cloud models at tool calling and long-context reasoning
- macOS requires Apple Silicon; Windows needs AVX2 with 16GB+ RAM recommended; Linux ships as AppImage
- A model runner/workbench, not a full autonomous agent by itself; untrusted MCP servers can run arbitrary code
- No built-in cloud fallback in the core app; hosted models, web search and team features need the separate Bionic app and paid tiers

## Cost discipline

- Decide your monthly ceiling before heavy use, not after the bill.
- Test with low-stakes tasks while you learn what LM Studio actually costs you in money, time and corrections.
- Re-check pricing monthly; agent pricing changes quietly and often.
