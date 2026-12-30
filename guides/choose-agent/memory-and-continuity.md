# Choosing an agent for: Memory and continuity

[All use-case guides](README.md) · [Repository home](../../README.md)

Checked 2026-12-30 against the dated snapshots in [data/agents.json](../../data/agents.json),
covering 48 active agent references (shut-down agents excluded from ranking). Ranking method, stated plainly: keyword match between this use case and each
agent's documented type, skill names and pricing snapshot in this reference.
It is a shortlist generator, not a benchmark. Confirm pricing and limits on
the official site before paying; anything unconfirmed is marked NOT VERIFIED.

| Rank | Agent | Documented type | Pricing snapshot (first line) | First documented limit |
|---:|---|---|---|---|
| 1 | [Personal.ai](../../agents/personal-ai/README.md) | Identity-bound AI memory and personal-intelligence platform: a personal model trained on your own messages and documents, now positioned mainly as MODEL-4 infrastructure for telecom operators | Official pricing page returned 404 on the 2026-12-28 check (it published no consumer plans when checked 2026-12-27); MODEL-4 pricing is sales-led and current terms are NOT VERIFIED | No transparent self-serve pricing: the official pricing page publishes no consumer plans; buying is sales-led |
| 2 | [Letta](../../agents/letta/README.md) | Stateful, self-improving personal-agent harness with persistent memory and identity, proactive schedules and messaging channels, hosted or fully local/self-hosted | Free: $0/month, up to 3 stateful agents, 5 MiB per memory repository, bring your own API keys or coding plan, credits purchasable (official docs pricing, checked 2026-12-30) | Developer-first surface: no no-code builder, and the connector catalog is narrow (messaging plus GitHub mainly) |
| 3 | [Leon](../../agents/leon/README.md) | Open-source, self-hosted personal AI assistant with its own agent loop (MIT) | Leon software: $0, open source under MIT | Leon Desktop 2.0 is explicitly pre-alpha; interfaces and behaviour may change |
| 4 | [Ask Proxy](../../agents/ask-proxy/README.md) | Hosted SMS/text personal agent; personal and work versions | Personal: $29/month billed annually ($348/year), unlimited texting and proactive support (checked 2026-12-29) | NOT VERIFIED |
| 5 | [Comma](../../agents/comma/README.md) | Hosted or self-hosted open-source personal/work agent (AGPL-3.0) organised around persistent tasks | Free: $0/month; unlimited chat on the included free model; bring your own key for advanced models | Hosted models, background tasks, cloud-computer runtime and storage consume credits; heavy use can exhaust a plan |
| 6 | [Folk](../../agents/folk/README.md) | Hosted messaging-native personal agent with characters, memory, skills, and a private cloud computer / sandbox per account (some accounts, per privacy policy) | Free: no card, subscription, or trial required to chat with characters, create characters, or play stories; daily usage limits apply and may differ by region (checked 2026-12-29) | NOT VERIFIED |
| 7 | [Pi](../../agents/pi/README.md) | Hosted conversational personal AI companion for web, iPhone and Android, centred on voice conversation, memory and everyday talk | Free: $0 on web, iPhone and Android; no paid consumer tier and no in-app purchases found 2026-12-26 | No documented connectors to email, calendar, files or office apps; it talks, it does not execute delegated work |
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
