# Choosing an agent for: Students and study

[All use-case guides](README.md) · [Repository home](../../README.md)

Checked 2027-01-02 against the dated snapshots in [data/agents.json](../../data/agents.json),
covering 57 active agent references (shut-down agents excluded from ranking; Muse itself is the reference subject and is not ranked). Ranking method, stated plainly: keyword match, weighted to each agent's documented type, between this use case and each
agent's documented type, skill names and pricing snapshot in this reference.
It is a shortlist generator, not a benchmark. Confirm pricing and limits on
the official site before paying; anything unconfirmed is marked NOT VERIFIED.

| Rank | Agent | Documented type | Pricing snapshot (first line) | First documented limit |
|---:|---|---|---|---|
| 1 | [Granola](../../agents/granola/README.md) | Bot-free AI notepad for meetings that transcribes device audio in the background, enhances your own rough notes, and lets you chat and search across meetings | Basic: $0/user/month — 30 days of meeting history, AI notes and chat, shared folders, templates, voice typing, Slack, MCP for personal notes from the last 30 days | Consent for transcription is your responsibility and varies by jurisdiction; notify participants |
| 2 | [Gemini Spark](../../agents/gemini-spark/README.md) | Managed cloud personal agent inside the Gemini app (mobile, Mac, web) | Tasks in Gemini (successor to Gemini Spark) is free of charge; Google stated on 2026-12-14 that everyday tasks were already free in 190+ countries (checked 2026-12-29) | Up to 15 tasks running at a given time; a schedule will not run while 15 are already running. |
| 3 | [Doti](../../agents/doti/README.md) | Hosted, messaging-first personal AI agent; individual consumers, 18+ | Free 7-day trial; a trial, not a free tier (checked 2026-12-29) | 18 or older; individual consumers only. |
| 4 | [Genspark](../../agents/genspark/README.md) | General-purpose AI workspace / multi-agent productivity platform | Free: $0 — 100 credits/day up to a lifetime free-credit allowance, 1 GB AI Drive, limited models/agents, Speakly 4,000 words/week | Credit system is complex: task costs vary, flagship models/media use credits, Free Quota is capped weekly, fair-use limits apply |
| 5 | [Jan](../../agents/jan/README.md) | Open-source local-first desktop AI assistant and model runner (Apache-2.0) | Jan desktop app: $0, open source; no paid desktop tier verified | Local quality and speed are bounded by RAM, GPU, storage and quantisation; README guidance: 8GB RAM for 3B models, 16GB for 7B, 32GB for 13B on macOS |
| 6 | [Orbits](../../agents/orbits/README.md) | Managed household app plus text/group-chat agent; shared Home and private You spaces | **Homepage offer:** sign up today and use Orbits for free; subscriptions will be introduced for new users later, and people who join today are told Orbits will stay free for them. Conditions and duration of that promise are NOT VERIFIED beyond the homepage wording. | Users must be at least 18 (or legal age in their jurisdiction) under the terms. |
| 7 | [Caddy](../../agents/caddy/README.md) | Hosted messaging assistant; optional iOS/Android management apps | Free to use in public beta (checked 2026-12-29) | Public-beta reliability: verify calendar changes, drafts and bookings before trusting them |
| 8 | [Fambot](../../agents/fambot/README.md) | Family-logistics AI assistant for parents; email/calendar reader with daily text digest. Beta product | Current: free while in beta, $0, no credit card required | Beta product launched September 2026; pricing, limits and features can change before general availability |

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
