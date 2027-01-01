# Choosing an agent for: Migrating from a chatbot

[All use-case guides](README.md) · [Repository home](../../README.md)

Checked 2027-01-01 against the dated snapshots in [data/agents.json](../../data/agents.json),
covering 54 active agent references (shut-down agents excluded from ranking; Muse itself is the reference subject and is not ranked). Ranking method, stated plainly: keyword match, weighted to each agent's documented type, between this use case and each
agent's documented type, skill names and pricing snapshot in this reference.
It is a shortlist generator, not a benchmark. Confirm pricing and limits on
the official site before paying; anything unconfirmed is marked NOT VERIFIED.

| Rank | Agent | Documented type | Pricing snapshot (first line) | First documented limit |
|---:|---|---|---|---|
| 1 | [SillyTavern](../../agents/sillytavern/README.md) | Locally installed LLM frontend for power users: character and persona chat, lorebooks, group chats and deep prompt control over any local or cloud model | Software: $0 — always free and open source under AGPL-3.0; no hosted service and no paid tier (checked 2026-12-30) | Frontend only: it ships no model, so you must connect a backend or API key before anything answers |
| 2 | [Open WebUI](../../agents/open-webui/README.md) | Self-hosted AI assistant platform and chat interface for local and cloud models, with knowledge bases, tools and multi-user controls | Self-hosted standard use: $0 — free for unlimited end users with original Open WebUI branding intact; you pay only for your server and any model APIs you connect | Not OSI open source since v0.6.6: the branding clause restricts rebranding above 50 users without an enterprise licence; do not describe it as plain BSD-3 or MIT |
| 3 | [Fyxer](../../agents/fyxer/README.md) | Hosted AI assistant across email, chat, calendar, and meetings; works inside Gmail/Outlook rather than replacing them | Free: $0, 400 credits/month, 3 personal Spaces; metered actions pause when credits run out (checked 2026-12-29) | Shared/group mailboxes (info@, sales@, Microsoft 365 shared mailboxes, Google Groups) are not supported; it connects to one person's inbox and calendar |
| 4 | [LocalAI](../../agents/localai/README.md) | Self-hosted open-source AI engine and personal/team assistant with saved agents, chats, files and multimodal models on your own hardware behind OpenAI/Anthropic-compatible APIs | Software: $0 — free and open source under MIT; no paid or hosted plan found on the official site or repository (checked 2026-12-30; hosted pricing NOT VERIFIED) | More an engine and platform than a turnkey consumer assistant: setup and model choice are on you |
| 5 | [Big-AGI](../../agents/big-agi/README.md) | Open-source multi-model AI workspace for experts: switch models mid-chat with your own API keys or local servers, compare models side by side in Beam, and self-host or use the hosted free/Pro tiers | Big-AGI Open (self-host): $0 software cost under MIT — you pay only for your infrastructure and model API usage | Approval caution: before self-hosting for a team, update to v2.2.0 or later and rotate any server-side vendor keys used on versions before 2.1.2, per the project's own security advisory GHSA-ch4v-7g48-395f |
| 6 | [LibreChat](../../agents/librechat/README.md) | Self-hosted AI assistant platform unifying cloud and local models with agents, MCP tools, memory and multi-user controls | Self-hosted software: $0 — free and MIT-licensed, no subscription for the application itself | No official hosted plan: installation, updates, backups, TLS and security are the operator's job, and the full stack needs MongoDB plus search/RAG services (Meilisearch, PostgreSQL/pgvector — NOT VERIFIED in this check) |
| 7 | [Martin](../../agents/martin/README.md) | Personal AI assistant / executive-assistant style agent for one individual, reachable across communication channels | Basic: $21/month billed yearly or $35/month billed monthly — basic models, limited proactive actions, 2 tasks at a time | No free plan; Basic limited to 2 tasks at a time, limited proactive actions, basic models |
| 8 | [OpenAI dots](../../agents/openai-dots/README.md) | Hosted always-on personal agent inside ChatGPT, with its own cloud computer and browser | Dots are not sold standalone; one dot is included with ChatGPT Plus at $20/month billed monthly, 18+ in supported regions, rollout may not have reached every eligible account (checked 2026-12-29) | Dots can still make mistakes; OpenAI itself says to review consequential work |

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
