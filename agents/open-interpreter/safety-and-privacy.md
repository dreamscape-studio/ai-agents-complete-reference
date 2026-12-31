# Open Interpreter — safety and privacy

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-27. Not affiliated with Open Interpreter or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Trust boundary

- No passwords, one-time codes, card numbers or identity documents in chat or connected tools.
- Other people's private data stays out unless they consented.
- Spending, sending in your name, deleting data or changing accounts waits for your explicit yes; silence is not approval.
- Keep your own export/backup so leaving Open Interpreter never means losing your data.

## Documented limits that affect safety

- Code-execution safety is the central risk: sandboxing reduces but does not remove it, especially under full access or rubber-stamped approvals
- Prompt injection via repository instructions, web content, MCP tools or skills can steer the agent; least privilege and review remain necessary
- Quality depends heavily on the chosen model and harness; low-cost models are less reliable on ambiguous long-horizon work
- Product-line confusion: Rust terminal agent, desktop app, legacy Python project and dormant 01 device work are distinct
- Former hosted-model service routed requests through Open Interpreter servers with logs kept up to 30 days (official privacy policy, past tense, updated 2026-12-29); desktop control availability NOT VERIFIED

## Network exposure

Local or self-hosted does not mean unreachable: keep any local API bound to localhost unless you deliberately put it behind authentication and a proxy, treat API keys and model-provider keys as secrets that never go into prompts or shared configs, and assume content the tool reads (web pages, files, tool output) can carry prompt injection aimed at the model.
