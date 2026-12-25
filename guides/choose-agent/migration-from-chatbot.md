# Choosing an agent for: Migrating from a chatbot

[All use-case guides](README.md) · [Repository home](../../README.md)

Checked 2026-12-25 against the dated snapshots in [data/agents.json](../../data/agents.json).
Ranking method, stated plainly: keyword match between this use case and each
agent's documented type, skill names and pricing snapshot in this reference.
It is a shortlist generator, not a benchmark. Confirm pricing and limits on
the official site before paying; anything unconfirmed is marked NOT VERIFIED.

| Rank | Agent | Documented type | Pricing snapshot (first line) | First documented limit |
|---:|---|---|---|---|
| 1 | [Fyxer](../../agents/fyxer/README.md) | Hosted AI assistant across email, chat, calendar, and meetings; works inside Gmail/Outlook rather than replacing them | NOT VERIFIED — no pricing snapshot recorded | NOT VERIFIED |
| 2 | [Town](../../agents/town/README.md) | Hosted work-focused personal assistant/agent, one per user, with team plans | Free: $0 forever, no card; 30 chat messages/month, weekly morning briefing, 7-day Pro trial on signup | Credit metering makes real monthly cost hard to predict; per-task credit cost is not published in sources checked |
| 3 | [Maverick](../../agents/maverick/README.md) | Hosted messaging-native personal assistant; beta reported | NOT VERIFIED — no pricing snapshot recorded | NOT VERIFIED |
| 4 | [Orbits](../../agents/orbits/README.md) | Managed household app plus text/group-chat agent; shared Home and private You spaces | **Homepage offer:** sign up today and use Orbits for free; subscriptions will be introduced for new users later, and people who join today are told Orbits will stay free for them. Conditions and duration of that promise  | Users must be at least 18 (or legal age in their jurisdiction) under the terms. |
| 5 | [Caddy](../../agents/caddy/README.md) | Hosted messaging assistant; optional iOS/Android management apps | NOT VERIFIED — no pricing snapshot recorded | NOT VERIFIED |
| 6 | [Comma](../../agents/comma/README.md) | Hosted or self-hosted open-source personal/work agent (AGPL-3.0) organised around persistent tasks | Free: $0/month; unlimited chat on the included free model; bring your own key for advanced models | Hosted models, background tasks, cloud-computer runtime and storage consume credits; heavy use can exhaust a plan |
| 7 | [Martin](../../agents/martin/README.md) | Personal AI assistant / executive-assistant style agent for one individual, reachable across communication channels | Basic: $21/month billed yearly or $35/month billed monthly — basic models, limited proactive actions, 2 tasks at a time | No free plan; Basic limited to 2 tasks at a time, limited proactive actions, basic models |
| 8 | [OpenClaw](../../agents/openclaw/README.md) | Open-source, self-hosted personal-agent platform (MIT) | OpenClaw software: $0 under the MIT licence | You own installation, updates, configuration, backups and security hardening |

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
