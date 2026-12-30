# Choosing an agent for: Self-hosted and privacy-first

[All use-case guides](README.md) · [Repository home](../../README.md)

Checked 2026-12-30 against the dated snapshots in [data/agents.json](../../data/agents.json),
covering 48 active agent references (shut-down agents excluded from ranking). Ranking method, stated plainly: keyword match between this use case and each
agent's documented type, skill names and pricing snapshot in this reference.
It is a shortlist generator, not a benchmark. Confirm pricing and limits on
the official site before paying; anything unconfirmed is marked NOT VERIFIED.

| Rank | Agent | Documented type | Pricing snapshot (first line) | First documented limit |
|---:|---|---|---|---|
| 1 | [Ollama](../../agents/ollama/README.md) | Local-first model runtime and assistant backend for running open models on your own machine, with CLI, local API and optional cloud models | Local use: $0 — run models on your own hardware with no subscription (official pricing page, checked 2026-12-29) | Ollama is a model runtime and assistant backend, not a complete personal agent by itself: memory, channels, scheduling and task execution must come from an app or agent framework built on it |
| 2 | [Jan](../../agents/jan/README.md) | Open-source local-first desktop AI assistant and model runner (Apache-2.0) | Jan desktop app: $0, open source; no paid desktop tier verified | Local quality and speed are bounded by RAM, GPU, storage and quantisation; README guidance: 8GB RAM for 3B models, 16GB for 7B, 32GB for 13B on macOS |
| 3 | [GPT4All](../../agents/gpt4all/README.md) | Free MIT-licensed desktop app, Python SDK and local inference ecosystem for running open-weight LLMs on consumer hardware | Snapshot checked 2026-12-28: GPT4All desktop app is free and open source, with no subscription fees or API charges stated on Nomic's official GPT4All page | Maintenance appears frozen: latest release v3.10.0 was in February 2025 and the main branch last pushed 2025-05-27; a reported non-maintained maintenance mode statement is NOT VERIFIED from a primary Nomic notice on the official download page |
| 4 | [LocalAI](../../agents/localai/README.md) | Self-hosted open-source AI engine and personal/team assistant with saved agents, chats, files and multimodal models on your own hardware behind OpenAI/Anthropic-compatible APIs | Software: $0 — free and open source under MIT; no paid or hosted plan found on the official site or repository (checked 2026-12-30; hosted pricing NOT VERIFIED) | More an engine and platform than a turnkey consumer assistant: setup and model choice are on you |
| 5 | [LM Studio](../../agents/lm-studio/README.md) | Free proprietary desktop app for macOS, Windows and Linux to download, chat with and serve open-weight LLMs locally, plus headless daemon, CLI and SDKs | LM Studio app + llmster (local): $0, free for personal and work use since 2025-07-08; you supply the hardware | Proprietary app: GUI and llmster runtime are closed-source; only CLI, SDKs and MLX engine are MIT |
| 6 | [Open Interpreter](../../agents/open-interpreter/README.md) | Open-source terminal coding/computer agent (Apache-2.0 Rust version), provider-agnostic and optimised for low-cost and open-weight models, plus a related desktop workstation app | Terminal agent: $0, Apache-2.0 software; hosted provider usage charged separately, local models avoid per-request fees | Code-execution safety is the central risk: sandboxing reduces but does not remove it, especially under full access or rubber-stamped approvals |
| 7 | [Open WebUI](../../agents/open-webui/README.md) | Self-hosted AI assistant platform and chat interface for local and cloud models, with knowledge bases, tools and multi-user controls | Self-hosted standard use: $0 — free for unlimited end users with original Open WebUI branding intact; you pay only for your server and any model APIs you connect | Not OSI open source since v0.6.6: the branding clause restricts rebranding above 50 users without an enterprise licence; do not describe it as plain BSD-3 or MIT |
| 8 | [LibreChat](../../agents/librechat/README.md) | Self-hosted AI assistant platform unifying cloud and local models with agents, MCP tools, memory and multi-user controls | Self-hosted software: $0 — free and MIT-licensed, no subscription for the application itself | No official hosted plan: installation, updates, backups, TLS and security are the operator's job, and the full stack needs MongoDB plus search/RAG services (Meilisearch, PostgreSQL/pgvector — NOT VERIFIED in this check) |

## One-week trial plan

1. Pick the top two agents above and run the same five real tasks on both.
2. Score each task: completed without help, needed correction, or failed.
3. Check the approval gates: nothing sends, pays, or publishes without you.
4. Export or delete your data once, before you depend on the agent.
5. Keep the winner only if its documented limits fit your weekly volume.

## Red flags for this use case

- Pricing with no dated source, or limits described only as "unlimited".
- No data export or deletion path you can test yourself.
- Actions on your accounts with no approval step you control.
