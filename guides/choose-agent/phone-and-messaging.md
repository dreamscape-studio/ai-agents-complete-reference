# Choosing an agent for: Phone and messaging agents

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
| 4 | [Instinct](../../agents/instinct/README.md) | Closed cloud personal assistant, text and phone first | Currently $0: Instinct's terms (revised 2026-11-17) state it is available without charge at present | Access has been invite/waitlist controlled; general availability is NOT VERIFIED |
| 5 | [Personal.ai](../../agents/personal-ai/README.md) | Identity-bound AI memory and personal-intelligence platform: a personal model trained on your own messages and documents, now positioned mainly as MODEL-4 infrastructure for telecom operators | Official pricing page returned 404 on the 2026-12-28 check (it published no consumer plans when checked 2026-12-27); MODEL-4 pricing is sales-led and current terms are NOT VERIFIED | No transparent self-serve pricing: the official pricing page publishes no consumer plans; buying is sales-led |
| 6 | [szn](../../agents/szn/README.md) | Hosted messaging-first personal assistant/agent, early preview / invitation-gated in sources checked | Unpublished / NOT VERIFIED | Platform risk: iMessage has no public agent API and Apple has restricted third-party iMessage services before; connection method is not publicly documented |
| 7 | [rabbit OS3](../../agents/rabbit-os3/README.md) | Cloud-coordinated agentic operating system / personal agent platform across web, desktop, messaging, connected computers and optional r1 hardware | New accounts: one-time free rabbit-hosted usage plus 30 free phone minutes, no card/key required | High-privilege local agent: terminal/file/app control is powerful and risky, especially in full-access modes |
| 8 | [Lindy](../../agents/lindy/README.md) | Hosted AI teammate / AI employee for individuals and teams, centred on Slack and connected work tools | Official pages conflicted on 2026-12-25 — verify in workspace Billing before purchase | Per-active-user billing grows quickly because anyone using Lindy in Slack takes a seat |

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
