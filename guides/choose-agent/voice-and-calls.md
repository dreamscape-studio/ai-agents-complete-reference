# Choosing an agent for: Voice and calls

[All use-case guides](README.md) · [Repository home](../../README.md)

Checked 2026-12-31 against the dated snapshots in [data/agents.json](../../data/agents.json),
covering 51 active agent references (shut-down agents excluded from ranking; Muse itself is the reference subject and is not ranked). Ranking method, stated plainly: keyword match, weighted to each agent's documented type, between this use case and each
agent's documented type, skill names and pricing snapshot in this reference.
It is a shortlist generator, not a benchmark. Confirm pricing and limits on
the official site before paying; anything unconfirmed is marked NOT VERIFIED.

| Rank | Agent | Documented type | Pricing snapshot (first line) | First documented limit |
|---:|---|---|---|---|
| 1 | [Pi](../../agents/pi/README.md) | Hosted conversational personal AI companion for web, iPhone and Android, centred on voice conversation, memory and everyday talk | Free: $0 on web, iPhone and Android; no paid consumer tier and no in-app purchases found 2026-12-26 | No documented connectors to email, calendar, files or office apps; it talks, it does not execute delegated work |
| 2 | [Delphi](../../agents/delphi/README.md) | Hosted Digital Mind: an expert digital twin and public knowledge network reached by chat and voice | Free: $0; 1M training words, network chat/voice, Discover, Insights, 40+ languages | Primarily an audience-facing representation of a person, not a general task-performing personal assistant |
| 3 | [Granola](../../agents/granola/README.md) | Bot-free AI notepad for meetings that transcribes device audio in the background, enhances your own rough notes, and lets you chat and search across meetings | Basic: $0/user/month — 30 days of meeting history, AI notes and chat, shared folders, templates, voice typing, Slack, MCP for personal notes from the last 30 days | Consent for transcription is your responsibility and varies by jurisdiction; notify participants |
| 4 | [Instinct](../../agents/instinct/README.md) | Closed cloud personal assistant, text and phone first | Currently $0: Instinct's terms (revised 2026-11-17) state it is available without charge at present | Access has been invite/waitlist controlled; general availability is NOT VERIFIED |
| 5 | [LM Studio](../../agents/lm-studio/README.md) | Free proprietary desktop app for macOS, Windows and Linux to download, chat with and serve open-weight LLMs locally, plus headless daemon, CLI and SDKs | LM Studio app + llmster (local): $0, free for personal and work use since 2025-07-08; you supply the hardware | Proprietary app: GUI and llmster runtime are closed-source; only CLI, SDKs and MLX engine are MIT |
| 6 | [Bee](../../agents/bee/README.md) | Wearable personal AI (Frontier wristband/clip and Eclipse phone attachment) that transcribes conversations in real time and builds searchable memory, summaries, insights and to-dos | Bee Basic: free with device — conversation summaries, 14 days of history | Recording-consent law is your responsibility; bystanders may not notice the LED in two-party-consent jurisdictions |
| 7 | [SillyTavern](../../agents/sillytavern/README.md) | Locally installed LLM frontend for power users: character and persona chat, lorebooks, group chats and deep prompt control over any local or cloud model | Software: $0 — always free and open source under AGPL-3.0; no hosted service and no paid tier (checked 2026-12-30) | Frontend only: it ships no model, so you must connect a backend or API key before anything answers |
| 8 | [Boardy](../../agents/boardy/README.md) | Closed AI introduction service reached by message, email, and optional call; no public product API found (NOT VERIFIED as a formal statement — no official API/SDK page was found on 2026-12-25) | Free: talking to Boardy and receiving introductions cost nothing (checked 2026-12-29) | You do not browse profiles or pick matches; Boardy decides fit, and the right person may not be in its network yet |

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
