# Choosing an agent for: Browser and web tasks

[All use-case guides](README.md) · [Repository home](../../README.md)

Checked 2027-01-01 against the dated snapshots in [data/agents.json](../../data/agents.json),
covering 54 active agent references (shut-down agents excluded from ranking; Muse itself is the reference subject and is not ranked). Ranking method, stated plainly: keyword match, weighted to each agent's documented type, between this use case and each
agent's documented type, skill names and pricing snapshot in this reference.
It is a shortlist generator, not a benchmark. Confirm pricing and limits on
the official site before paying; anything unconfirmed is marked NOT VERIFIED.

| Rank | Agent | Documented type | Pricing snapshot (first line) | First documented limit |
|---:|---|---|---|---|
| 1 | [Gemini Spark](../../agents/gemini-spark/README.md) | Managed cloud personal agent inside the Gemini app (mobile, Mac, web) | Tasks in Gemini (successor to Gemini Spark) is free of charge; Google stated on 2026-12-14 that everyday tasks were already free in 190+ countries (checked 2026-12-29) | Up to 15 tasks running at a given time; a schedule will not run while 15 are already running. |
| 2 | [OpenAI dots](../../agents/openai-dots/README.md) | Hosted always-on personal agent inside ChatGPT, with its own cloud computer and browser | Dots are not sold standalone; one dot is included with ChatGPT Plus at $20/month billed monthly, 18+ in supported regions, rollout may not have reached every eligible account (checked 2026-12-29) | Dots can still make mistakes; OpenAI itself says to review consequential work |
| 3 | [NextChat](../../agents/nextchat/README.md) | Open-source multi-provider AI chat client for web, desktop and mobile: one-click or Docker deployment with your own API keys, prompt masks, plugins, artifacts and optional MCP — with a stale-release security warning (see limits) | Open-source self-deployment: $0 software cost under MIT — you pay for hosting (for example Vercel/Docker) and your own provider API usage | DO NOT DEPLOY AS-IS: tagged release v2.16.1 (2025-07-29) does not contain the October 2026 fix for unauthenticated MCP server actions (issue #6757, PR #6889 merged 2026-10-20); deploy a current main build with CODE set, or keep MCP disabled, and get explicit approval before any public deployment |
| 4 | [Pi](../../agents/pi/README.md) | Hosted conversational personal AI companion for web, iPhone and Android, centred on voice conversation, memory and everyday talk | Free: $0 on web, iPhone and Android; no paid consumer tier and no in-app purchases found 2026-12-26 | No documented connectors to email, calendar, files or office apps; it talks, it does not execute delegated work |
| 5 | [Pally](../../agents/pally/README.md) | Closed cloud assistant inside existing messaging apps; optional cloud Mac | Free: $0, described as almost unlimited usage; the limit refills through the week and chat continues at the limit | Numerical usage limit is unpublished |
| 6 | [rabbit OS3](../../agents/rabbit-os3/README.md) | Cloud-coordinated agentic operating system / personal agent platform across web, desktop, messaging, connected computers and optional r1 hardware | New accounts: one-time free rabbit-hosted usage plus 30 free phone minutes, no card/key required | High-privilege local agent: terminal/file/app control is powerful and risky, especially in full-access modes |
| 7 | [Boski](../../agents/boski/README.md) | Hosted consumer personal agent, messaging-first, focused on money-saving errands and shopping | Free: free usage allowance that refills each week; exact allowance unpublished in sources checked | Very new company/product with a major pivot/relaunch in October 2026; independent evidence is thin |
| 8 | [Manus](../../agents/manus/README.md) | Hosted general-purpose autonomous task agent with cloud computer/sandbox, desktop app and API | Free: $0/month; 300 credits/day, Manus 2.0 Lite, 3 tasks at once, 2 automations | Credit system with no fixed published per-task price; cost predictability is weak |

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
