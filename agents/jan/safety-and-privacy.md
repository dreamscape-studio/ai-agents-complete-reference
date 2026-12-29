# Jan — safety and privacy

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-27. Not affiliated with Jan or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Trust boundary

- No passwords, one-time codes, card numbers or identity documents in chat or connected tools.
- Other people's private data stays out unless they consented.
- Spending, sending in your name, deleting data or changing accounts waits for your explicit yes; silence is not approval.
- Keep your own export/backup so leaving Jan never means losing your data.

## Documented limits that affect safety

- Local quality and speed are bounded by RAM, GPU, storage and quantisation; README guidance: 8GB RAM for 3B models, 16GB for 7B, 32GB for 13B on macOS
- Offline applies to local-model use; cloud providers, web search/fetch, downloads and external MCP services send data outside the machine
- Principally single-user desktop; no official mobile or multi-user team edition verified
- 0.x versioning: settings, CLI surface and integrations may change between releases
- Small local models can produce confident errors; source checking still required for professional, medical, legal or financial work

## Network exposure

Local or self-hosted does not mean unreachable: keep any local API bound to localhost unless you deliberately put it behind authentication and a proxy, treat API keys and model-provider keys as secrets that never go into prompts or shared configs, and assume content the tool reads (web pages, files, tool output) can carry prompt injection aimed at the model.
