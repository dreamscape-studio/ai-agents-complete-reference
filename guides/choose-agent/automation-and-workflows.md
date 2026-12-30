# Choosing an agent for: Automation and workflows

[All use-case guides](README.md) · [Repository home](../../README.md)

Checked 2026-12-30 against the dated snapshots in [data/agents.json](../../data/agents.json),
covering 48 active agent references (shut-down agents excluded from ranking). Ranking method, stated plainly: keyword match between this use case and each
agent's documented type, skill names and pricing snapshot in this reference.
It is a shortlist generator, not a benchmark. Confirm pricing and limits on
the official site before paying; anything unconfirmed is marked NOT VERIFIED.

| Rank | Agent | Documented type | Pricing snapshot (first line) | First documented limit |
|---:|---|---|---|---|
| 1 | [AnythingLLM](../../agents/anythingllm/README.md) | A local-first, open-source AI workspace for document chat, retrieval-augmented generation, and agents across desktop, self-hosted, and managed-cloud deployments | Snapshot checked 2026-12-28: AnythingLLM Desktop for macOS, Windows, and Linux is free, and the MIT-licensed Docker edition is free to self-host, excluding infrastructure and any external model costs | Hosted Cloud has no built-in LLM and requires a connected local runtime or a cloud-provider API key |
| 2 | [Letta](../../agents/letta/README.md) | Stateful, self-improving personal-agent harness with persistent memory and identity, proactive schedules and messaging channels, hosted or fully local/self-hosted | Free: $0/month, up to 3 stateful agents, 5 MiB per memory repository, bring your own API keys or coding plan, credits purchasable (official docs pricing, checked 2026-12-30) | Developer-first surface: no no-code builder, and the connector catalog is narrow (messaging plus GitHub mainly) |
| 3 | [LibreChat](../../agents/librechat/README.md) | Self-hosted AI assistant platform unifying cloud and local models with agents, MCP tools, memory and multi-user controls | Self-hosted software: $0 — free and MIT-licensed, no subscription for the application itself | No official hosted plan: installation, updates, backups, TLS and security are the operator's job, and the full stack needs MongoDB plus search/RAG services (Meilisearch, PostgreSQL/pgvector — NOT VERIFIED in this check) |
| 4 | [Comma](../../agents/comma/README.md) | Hosted or self-hosted open-source personal/work agent (AGPL-3.0) organised around persistent tasks | Free: $0/month; unlimited chat on the included free model; bring your own key for advanced models | Hosted models, background tasks, cloud-computer runtime and storage consume credits; heavy use can exhaust a plan |
| 5 | [Manus](../../agents/manus/README.md) | Hosted general-purpose autonomous task agent with cloud computer/sandbox, desktop app and API | Free: $0/month; 300 credits/day, Manus 2.0 Lite, 3 tasks at once, 2 automations | Credit system with no fixed published per-task price; cost predictability is weak |
| 6 | [LocalAI](../../agents/localai/README.md) | Self-hosted open-source AI engine and personal/team assistant with saved agents, chats, files and multimodal models on your own hardware behind OpenAI/Anthropic-compatible APIs | Software: $0 — free and open source under MIT; no paid or hosted plan found on the official site or repository (checked 2026-12-30; hosted pricing NOT VERIFIED) | More an engine and platform than a turnkey consumer assistant: setup and model choice are on you |
| 7 | [Open Interpreter](../../agents/open-interpreter/README.md) | Open-source terminal coding/computer agent (Apache-2.0 Rust version), provider-agnostic and optimised for low-cost and open-weight models, plus a related desktop workstation app | Terminal agent: $0, Apache-2.0 software; hosted provider usage charged separately, local models avoid per-request fees | Code-execution safety is the central risk: sandboxing reduces but does not remove it, especially under full access or rubber-stamped approvals |
| 8 | [Khoj](../../agents/khoj/README.md) | Self-hosted open-source personal AI second brain over your documents and the web, with custom agents and scheduled automations | Self-hosted software: $0 licence fee under AGPL-3.0 | Maintenance mode: only bug fixes and targeted high-value features; successor project is Pipali |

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
