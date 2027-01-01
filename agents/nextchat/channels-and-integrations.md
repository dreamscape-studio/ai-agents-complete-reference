# NextChat — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2027-01-01. Not affiliated with NextChat or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Where it lives

Open-source multi-provider AI chat client for web, desktop and mobile: one-click or Docker deployment with your own API keys, prompt masks, plugins, artifacts and optional MCP — with a stale-release security warning (see limits). Official links are in [sources.md](sources.md).

## Documented surface

- Multi-provider chat: OpenAI, Azure, Anthropic, Google Gemini, DeepSeek, Groq and more via API keys
- Self-deployed model compatibility, including LocalAI and RWKV-Runner style local servers
- Masks: create, share and debug reusable prompt templates with preset context
- Plugins for network search, calculator and other APIs, plus an awesome-prompts library
- Artifacts: preview, copy and share generated content and webpages in a separate window
- Optional MCP support (ENABLE_MCP) with an MCP market, gated by the access code on current main
- Markdown, LaTeX, Mermaid and code highlighting with streaming responses
- Responsive PWA with dark mode, compact desktop clients, and an iOS app
- Chat history stored locally in the browser, with optional WebDAV/Upstash synchronisation
- Access-code protection (CODE) and custom model lists via environment variables

## Integration discipline

- Connect the least-privilege account first; widen only after a week of clean runs.
- Anything not listed above is NOT VERIFIED for NextChat; confirm on official pages before relying on it.
- Keep an export of your data outside NextChat so leaving stays possible.
