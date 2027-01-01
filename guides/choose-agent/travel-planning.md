# Choosing an agent for: Travel planning

[All use-case guides](README.md) · [Repository home](../../README.md)

Checked 2027-01-01 against the dated snapshots in [data/agents.json](../../data/agents.json),
covering 54 active agent references (shut-down agents excluded from ranking; Muse itself is the reference subject and is not ranked). Ranking method, stated plainly: keyword match, weighted to each agent's documented type, between this use case and each
agent's documented type, skill names and pricing snapshot in this reference.
It is a shortlist generator, not a benchmark. Confirm pricing and limits on
the official site before paying; anything unconfirmed is marked NOT VERIFIED.

| Rank | Agent | Documented type | Pricing snapshot (first line) | First documented limit |
|---:|---|---|---|---|
| 1 | [Instinct](../../agents/instinct/README.md) | Closed cloud personal assistant, text and phone first | Currently $0: Instinct's terms (revised 2026-11-17) state it is available without charge at present | Access has been invite/waitlist controlled; general availability is NOT VERIFIED |
| 2 | [Hark Pro](../../agents/hark-pro/README.md) | Closed cloud personal-agent app with a cloud computer-use agent (Handoff) | Hark Pro: $0/month, all features, unpublished usage cap | Usage limits are described only as multiples, not concrete quotas |
| 3 | [Gemini Spark](../../agents/gemini-spark/README.md) | Managed cloud personal agent inside the Gemini app (mobile, Mac, web) | Tasks in Gemini (successor to Gemini Spark) is free of charge; Google stated on 2026-12-14 that everyday tasks were already free in 190+ countries (checked 2026-12-29) | Up to 15 tasks running at a given time; a schedule will not run while 15 are already running. |
| 4 | [Doti](../../agents/doti/README.md) | Hosted, messaging-first personal AI agent; individual consumers, 18+ | Free 7-day trial; a trial, not a free tier (checked 2026-12-29) | 18 or older; individual consumers only. |
| 5 | [Folk](../../agents/folk/README.md) | Hosted messaging-native personal agent with characters, memory, skills, and a private cloud computer / sandbox per account (some accounts, per privacy policy) | Free: no card, subscription, or trial required to chat with characters, create characters, or play stories; daily usage limits apply and may differ by region (checked 2026-12-29) | Character/chat-first surface: task execution depth beyond chat is NOT VERIFIED |
| 6 | [Rene](../../agents/rene/README.md) | Hosted messaging personal agent, currently positioned as a personal health/life-planning agent | Free to start, no credit card required (homepage) | Paid pricing, free limits, credits and entitlements are not clearly published on the official website |
| 7 | [Caddy](../../agents/caddy/README.md) | Hosted messaging assistant; optional iOS/Android management apps | Free to use in public beta (checked 2026-12-29) | Public-beta reliability: verify calendar changes, drafts and bookings before trusting them |
| 8 | [Ohai](../../agents/ohai/README.md) | Household/family AI assistant; shared-calendar and task-coordination app | Free version: $0; reminders, meal planning and lists described as core free features; exact free limits unpublished | Shared household calendars and family task coordination are Premium features |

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
