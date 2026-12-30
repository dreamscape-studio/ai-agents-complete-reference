# Choosing an agent for: Browser and web tasks

[All use-case guides](README.md) · [Repository home](../../README.md)

Checked 2026-12-30 against the dated snapshots in [data/agents.json](../../data/agents.json),
covering 48 active agent references (shut-down agents excluded from ranking). Ranking method, stated plainly: keyword match between this use case and each
agent's documented type, skill names and pricing snapshot in this reference.
It is a shortlist generator, not a benchmark. Confirm pricing and limits on
the official site before paying; anything unconfirmed is marked NOT VERIFIED.

| Rank | Agent | Documented type | Pricing snapshot (first line) | First documented limit |
|---:|---|---|---|---|
| 1 | [Khoj](../../agents/khoj/README.md) | Self-hosted open-source personal AI second brain over your documents and the web, with custom agents and scheduled automations | Self-hosted software: $0 licence fee under AGPL-3.0 | Maintenance mode: only bug fixes and targeted high-value features; successor project is Pipali |
| 2 | [Pally](../../agents/pally/README.md) | Closed cloud assistant inside existing messaging apps; optional cloud Mac | Free: $0, described as almost unlimited usage; the limit refills through the week and chat continues at the limit | Numerical usage limit is unpublished |
| 3 | [Gemini Spark](../../agents/gemini-spark/README.md) | Managed cloud personal agent inside the Gemini app (mobile, Mac, web) | Tasks in Gemini (successor to Gemini Spark) is free of charge; Google stated on 2026-12-14 that everyday tasks were already free in 190+ countries (checked 2026-12-29) | Up to 15 tasks running at a given time; a schedule will not run while 15 are already running. |
| 4 | [OpenAI dots](../../agents/openai-dots/README.md) | Hosted always-on personal agent inside ChatGPT, with its own cloud computer and browser | Dots are not sold standalone; one dot is included with ChatGPT Plus at $20/month billed monthly, 18+ in supported regions, rollout may not have reached every eligible account (checked 2026-12-29) | NOT VERIFIED |
| 5 | [Manus](../../agents/manus/README.md) | Hosted general-purpose autonomous task agent with cloud computer/sandbox, desktop app and API | Free: $0/month; 300 credits/day, Manus 2.0 Lite, 3 tasks at once, 2 automations | Credit system with no fixed published per-task price; cost predictability is weak |
| 6 | [Doti](../../agents/doti/README.md) | Hosted, messaging-first personal AI agent; individual consumers, 18+ | Free 7-day trial; a trial, not a free tier (checked 2026-12-29) | 18 or older; individual consumers only. |
| 7 | [Pi](../../agents/pi/README.md) | Hosted conversational personal AI companion for web, iPhone and Android, centred on voice conversation, memory and everyday talk | Free: $0 on web, iPhone and Android; no paid consumer tier and no in-app purchases found 2026-12-26 | No documented connectors to email, calendar, files or office apps; it talks, it does not execute delegated work |
| 8 | [Aider](../../agents/aider/README.md) | Open-source terminal AI pair-programming tool that edits code in a local Git repository using a chosen LLM | Snapshot checked 2026-12-28: Aider itself is free open-source software under Apache-2.0, with no Aider subscription or seat price found on its official site | A capable model is still required: hosted APIs need an account and key, while local models need suitable hardware and context settings |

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
