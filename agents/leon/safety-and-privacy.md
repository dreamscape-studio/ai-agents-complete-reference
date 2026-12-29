# Leon — safety and privacy

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-27. Not affiliated with Leon or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Trust boundary

- No passwords, one-time codes, card numbers or identity documents in chat or connected tools.
- Other people's private data stays out unless they consented.
- Spending, sending in your name, deleting data or changing accounts waits for your explicit yes; silence is not approval.
- Keep your own export/backup so leaving Leon never means losing your data.

## Documented limits that affect safety

- Leon Desktop 2.0 is explicitly pre-alpha; interfaces and behaviour may change
- New 2.0 documentation is still being written; older guides mostly describe the previous version
- The Windows installer is currently unsigned and may trigger warnings
- Running from source needs technical setup: Node.js 24+, pnpm and local troubleshooting
- Remote-model API and hosting costs are the owner's; project benchmark claims are selected-task comparisons, not independent proof

## Network exposure

Local or self-hosted does not mean unreachable: keep any local API bound to localhost unless you deliberately put it behind authentication and a proxy, treat API keys and model-provider keys as secrets that never go into prompts or shared configs, and assume content the tool reads (web pages, files, tool output) can carry prompt injection aimed at the model.
