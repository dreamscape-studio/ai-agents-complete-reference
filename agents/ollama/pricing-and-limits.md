# Ollama — pricing and limits

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-29. Not affiliated with Ollama or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Pricing snapshot, 2026-12-29

- Local use: $0 — run models on your own hardware with no subscription (official pricing page, checked 2026-12-29)
- Pay as you go (cloud): $0 base, pay per token for cloud models, 3 concurrent requests, no service fees (official pricing page, checked 2026-12-29)
- Pro (cloud): $16.67/month billed annually ($200/year) with $60 of usage credits per month and access to larger pro models; $20/month monthly billing reported on the official pricing page in December 2026 checks
- Max (cloud): $100/month with $300 of usage credits per month, early access to newest models and 10 concurrent requests (official pricing page, checked 2026-12-29)
- Team (cloud, early access): $500/month, unlimited users, $1,000 of shared usage credits per month, 10 concurrent requests (official pricing page, checked 2026-12-29)

Prices are a dated snapshot from official/public sources; confirm at checkout or on the official site before paying. NOT VERIFIED where marked.

## Documented limits

- Ollama is a model runtime and assistant backend, not a complete personal agent by itself: memory, channels, scheduling and task execution must come from an app or agent framework built on it
- Local quality and speed are bounded by the user's RAM, VRAM and CPU/GPU; large models may not fit or may run slowly on consumer hardware
- Model licences vary by model and are separate from Ollama's MIT licence; check each model's terms before commercial use
- Cloud use sends prompts to Ollama's servers, needs an account/API key, and is billed per token beyond included credits; unused included credits do not roll over (official pricing FAQ, checked 2026-12-29)
- Compatibility is a subset: official docs note some Anthropic/OpenAI features (for example hosted web search and some tool controls) are not fully supported, and cloud structured outputs are unsupported

## Cost discipline

- Decide your monthly ceiling before heavy use, not after the bill.
- Test with low-stakes tasks while you learn what Ollama actually costs you in money, time and corrections.
- Re-check pricing monthly; agent pricing changes quietly and often.
