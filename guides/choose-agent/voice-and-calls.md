# Choosing an agent for: Voice and calls

[All use-case guides](README.md) · [Repository home](../../README.md)

Checked 2026-12-29 against the dated snapshots in [data/agents.json](../../data/agents.json),
covering 45 active agent references (shut-down agents excluded from ranking). Ranking method, stated plainly: keyword match between this use case and each
agent's documented type, skill names and pricing snapshot in this reference.
It is a shortlist generator, not a benchmark. Confirm pricing and limits on
the official site before paying; anything unconfirmed is marked NOT VERIFIED.

| Rank | Agent | Documented type | Pricing snapshot (first line) | First documented limit |
|---:|---|---|---|---|
| 1 | [Delphi](../../agents/delphi/README.md) | Hosted Digital Mind: an expert digital twin and public knowledge network reached by chat and voice | Free: $0; 1M training words, network chat/voice, Discover, Insights, 40+ languages | Primarily an audience-facing representation of a person, not a general task-performing personal assistant |
| 2 | [LM Studio](../../agents/lm-studio/README.md) | Free proprietary desktop app for macOS, Windows and Linux to download, chat with and serve open-weight LLMs locally, plus headless daemon, CLI and SDKs | LM Studio app + llmster (local): $0, free for personal and work use since 2025-07-08; you supply the hardware | Proprietary app: GUI and llmster runtime are closed-source; only CLI, SDKs and MLX engine are MIT |
| 3 | [Pi](../../agents/pi/README.md) | Hosted conversational personal AI companion for web, iPhone and Android, centred on voice conversation, memory and everyday talk | Free: $0 on web, iPhone and Android; no paid consumer tier and no in-app purchases found 2026-12-26 | No documented connectors to email, calendar, files or office apps; it talks, it does not execute delegated work |
| 4 | [Lindy](../../agents/lindy/README.md) | Hosted AI teammate / AI employee for individuals and teams, centred on Slack and connected work tools | Official pages conflicted on 2026-12-25 — verify in workspace Billing before purchase | Per-active-user billing grows quickly because anyone using Lindy in Slack takes a seat |
| 5 | [Instinct](../../agents/instinct/README.md) | Closed cloud personal assistant, text and phone first | Currently $0: Instinct's terms (revised 2026-11-17) state it is available without charge at present | Access has been invite/waitlist controlled; general availability is NOT VERIFIED |
| 6 | [Open WebUI](../../agents/open-webui/README.md) | Self-hosted AI assistant platform and chat interface for local and cloud models, with knowledge bases, tools and multi-user controls | Self-hosted standard use: $0 — free for unlimited end users with original Open WebUI branding intact; you pay only for your server and any model APIs you connect | Not OSI open source since v0.6.6: the branding clause restricts rebranding above 50 users without an enterprise licence; do not describe it as plain BSD-3 or MIT |
| 7 | [Martin](../../agents/martin/README.md) | Personal AI assistant / executive-assistant style agent for one individual, reachable across communication channels | Basic: $21/month billed yearly or $35/month billed monthly — basic models, limited proactive actions, 2 tasks at a time | No free plan; Basic limited to 2 tasks at a time, limited proactive actions, basic models |
| 8 | [Ollama](../../agents/ollama/README.md) | Local-first model runtime and assistant backend for running open models on your own machine, with CLI, local API and optional cloud models | Local use: $0 — run models on your own hardware with no subscription (official pricing page, checked 2026-12-29) | Ollama is a model runtime and assistant backend, not a complete personal agent by itself: memory, channels, scheduling and task execution must come from an app or agent framework built on it |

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
