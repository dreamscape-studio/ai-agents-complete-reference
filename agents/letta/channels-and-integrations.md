# Letta — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-30. Not affiliated with Letta or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Where it lives

Stateful, self-improving personal-agent harness with persistent memory and identity, proactive schedules and messaging channels, hosted or fully local/self-hosted. Official links are in [sources.md](sources.md).

## Documented surface

- Git-versioned memory filesystem (MemFS) with memory blocks and background dreaming/reflection that consolidates what the agent learned
- Persistent identity across conversations: one agent, many conversations, shared memory and message search
- Skills the agent can create or import, system-prompt learning, and mods that extend the harness
- Subagents for delegated work, plus schedules, crons and heartbeats for proactive runs
- Messaging channels: Telegram, WhatsApp, Slack, Discord and Signal, plus custom channels on the local backend
- Model switching across API providers, coding plans, gateways and local inference (Ollama, LM Studio, llama.cpp, OpenAI-compatible endpoints)
- CLI install via npm (@letta-ai/letta-code, Node.js 22.19+) or uv/pipx, plus web, desktop and mobile access via chat.letta.com
- Headless and CI mode for unattended runs with the same memory
- Remote computers and cloud sandboxes for heavier work, billed per running hour
- TypeScript Agent SDK to embed stateful agents in your own applications

## Integration discipline

- Connect the least-privilege account first; widen only after a week of clean runs.
- Anything not listed above is NOT VERIFIED for Letta; confirm on official pages before relying on it.
- Keep an export of your data outside Letta so leaving stays possible.
