# Ollama — safety and privacy

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-29. Not affiliated with Ollama or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Trust boundary

- No passwords, one-time codes, card numbers or identity documents in chat or connected tools.
- Other people's private data stays out unless they consented.
- Spending, sending in your name, deleting data or changing accounts waits for your explicit yes; silence is not approval.
- Keep your own export/backup so leaving Ollama never means losing your data.

## Documented limits that affect safety

- Ollama is a model runtime and assistant backend, not a complete personal agent by itself: memory, channels, scheduling and task execution must come from an app or agent framework built on it
- Local quality and speed are bounded by the user's RAM, VRAM and CPU/GPU; large models may not fit or may run slowly on consumer hardware
- Model licences vary by model and are separate from Ollama's MIT licence; check each model's terms before commercial use
- Cloud use sends prompts to Ollama's servers, needs an account/API key, and is billed per token beyond included credits; unused included credits do not roll over (official pricing FAQ, checked 2026-12-29)
- Compatibility is a subset: official docs note some Anthropic/OpenAI features (for example hosted web search and some tool controls) are not fully supported, and cloud structured outputs are unsupported

## Network exposure

Local or self-hosted does not mean unreachable: keep any local API bound to localhost unless you deliberately put it behind authentication and a proxy, treat API keys and model-provider keys as secrets that never go into prompts or shared configs, and assume content the tool reads (web pages, files, tool output) can carry prompt injection aimed at the model.
