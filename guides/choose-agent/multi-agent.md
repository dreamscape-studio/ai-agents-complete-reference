# Choosing an agent for: Multi-agent orchestration

[All use-case guides](README.md) · [Repository home](../../README.md)

Checked 2027-01-02 against the dated snapshots in [data/agents.json](../../data/agents.json),
covering 57 active agent references (shut-down agents excluded from ranking; Muse itself is the reference subject and is not ranked). Ranking method, stated plainly: keyword match, weighted to each agent's documented type, between this use case and each
agent's documented type, skill names and pricing snapshot in this reference.
It is a shortlist generator, not a benchmark. Confirm pricing and limits on
the official site before paying; anything unconfirmed is marked NOT VERIFIED.

| Rank | Agent | Documented type | Pricing snapshot (first line) | First documented limit |
|---:|---|---|---|---|
| 1 | [CrewAI](../../agents/crewai/README.md) | Open-source Python framework for multi-agent systems: role-based Crews of agents plus event-driven Flows, with the commercial CrewAI AMP platform for deployment and governance | Open-source framework: $0 software cost under MIT — you run it on your infrastructure and pay your model provider (checked 2027-01-02) | Approval caution: crews can call tools and APIs autonomously — gate anything that sends, pays or deletes behind human-in-the-loop approval |
| 2 | [LibreChat](../../agents/librechat/README.md) | Self-hosted AI assistant platform unifying cloud and local models with agents, MCP tools, memory and multi-user controls | Self-hosted software: $0 — free and MIT-licensed, no subscription for the application itself | No official hosted plan: installation, updates, backups, TLS and security are the operator's job, and the full stack needs MongoDB plus search/RAG services (Meilisearch, PostgreSQL/pgvector — NOT VERIFIED in this check) |
| 3 | [AutoGPT](../../agents/autogpt/README.md) | Hosted and self-hostable AI-agent platform: specialist AI Experts coordinated by Otto, plus a visual block workflow builder for repeatable agent workflows | Self-hosted: $0 software cost to run yourself — you supply infrastructure and model access and pay those costs (checked 2027-01-02) | Approval caution: Experts can act through connected apps — set per-Expert account access and spending caps before scheduling anything unattended |
| 4 | [LocalAI](../../agents/localai/README.md) | Self-hosted open-source AI engine and personal/team assistant with saved agents, chats, files and multimodal models on your own hardware behind OpenAI/Anthropic-compatible APIs | Software: $0 — free and open source under MIT; no paid or hosted plan found on the official site or repository (checked 2026-12-30; hosted pricing NOT VERIFIED) | More an engine and platform than a turnkey consumer assistant: setup and model choice are on you |
| 5 | [Lindy](../../agents/lindy/README.md) | Hosted AI teammate / AI employee for individuals and teams, centred on Slack and connected work tools | Official pages conflicted on 2026-12-25 — verify in workspace Billing before purchase | Per-active-user billing grows quickly because anyone using Lindy in Slack takes a seat |
| 6 | [AnythingLLM](../../agents/anythingllm/README.md) | A local-first, open-source AI workspace for document chat, retrieval-augmented generation, and agents across desktop, self-hosted, and managed-cloud deployments | Snapshot checked 2026-12-28: AnythingLLM Desktop for macOS, Windows, and Linux is free, and the MIT-licensed Docker edition is free to self-host, excluding infrastructure and any external model costs | Hosted Cloud has no built-in LLM and requires a connected local runtime or a cloud-provider API key |
| 7 | [Open WebUI](../../agents/open-webui/README.md) | Self-hosted AI assistant platform and chat interface for local and cloud models, with knowledge bases, tools and multi-user controls | Self-hosted standard use: $0 — free for unlimited end users with original Open WebUI branding intact; you pay only for your server and any model APIs you connect | Not OSI open source since v0.6.6: the branding clause restricts rebranding above 50 users without an enterprise licence; do not describe it as plain BSD-3 or MIT |
| 8 | [PrivateGPT](../../agents/privategpt/README.md) | Open-source private AI API layer for local models: document ingestion, retrieval with citations (RAG), tools, MCP connectors and database/CSV access behind a Claude-style messages API — a developer backend, not a general-purpose assistant | PrivateGPT open source: $0 software cost under Apache-2.0 — you pay for hardware/hosting and the local models you run | Approval caution: approve it only for its narrow scope — private document Q&A/RAG backends; it is not a general assistant, has no consumer app, and the workbench UI is a demonstrator, not the product |
| 9 | [Town](../../agents/town/README.md) | Hosted work-focused personal assistant/agent, one per user, with team plans | Free: $0 forever, no card; 30 chat messages/month, weekly morning briefing, 7-day Pro trial on signup | Credit metering makes real monthly cost hard to predict; per-task credit cost is not published in sources checked |
| 10 | [NextChat](../../agents/nextchat/README.md) | Open-source multi-provider AI chat client for web, desktop and mobile: one-click or Docker deployment with your own API keys, prompt masks, plugins, artifacts and optional MCP — with a stale-release security warning (see limits) | Open-source self-deployment: $0 software cost under MIT — you pay for hosting (for example Vercel/Docker) and your own provider API usage | DO NOT DEPLOY AS-IS: tagged release v2.16.1 (2025-07-29) does not contain the October 2026 fix for unauthenticated MCP server actions (issue #6757, PR #6889 merged 2026-10-20); deploy a current main build with CODE set, or keep MCP disabled, and get explicit approval before any public deployment |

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
