# Choosing an agent for: Calendar and scheduling

[All use-case guides](README.md) · [Repository home](../../README.md)

Checked 2027-01-01 against the dated snapshots in [data/agents.json](../../data/agents.json),
covering 54 active agent references (shut-down agents excluded from ranking; Muse itself is the reference subject and is not ranked). Ranking method, stated plainly: keyword match, weighted to each agent's documented type, between this use case and each
agent's documented type, skill names and pricing snapshot in this reference.
It is a shortlist generator, not a benchmark. Confirm pricing and limits on
the official site before paying; anything unconfirmed is marked NOT VERIFIED.

| Rank | Agent | Documented type | Pricing snapshot (first line) | First documented limit |
|---:|---|---|---|---|
| 1 | [Reclaim](../../agents/reclaim/README.md) | AI calendar and scheduling assistant layered on Google Calendar or Outlook that auto-schedules focus time, habits, tasks, buffers and smart meetings by priority | Lite: free forever, 1 user — 1-week scheduling range, up to 2 connected calendars, 1 Scheduling Link, 1 Habit, Google Tasks | Auto-rescheduling can move flexible events unexpectedly without locking settings; review moves weekly |
| 2 | [Fyxer](../../agents/fyxer/README.md) | Hosted AI assistant across email, chat, calendar, and meetings; works inside Gmail/Outlook rather than replacing them | Free: $0, 400 credits/month, 3 personal Spaces; metered actions pause when credits run out (checked 2026-12-29) | Shared/group mailboxes (info@, sales@, Microsoft 365 shared mailboxes, Google Groups) are not supported; it connects to one person's inbox and calendar |
| 3 | [Granola](../../agents/granola/README.md) | Bot-free AI notepad for meetings that transcribes device audio in the background, enhances your own rough notes, and lets you chat and search across meetings | Basic: $0/user/month — 30 days of meeting history, AI notes and chat, shared folders, templates, voice typing, Slack, MCP for personal notes from the last 30 days | Consent for transcription is your responsibility and varies by jurisdiction; notify participants |
| 4 | [Ohai](../../agents/ohai/README.md) | Household/family AI assistant; shared-calendar and task-coordination app | Free version: $0; reminders, meal planning and lists described as core free features; exact free limits unpublished | Shared household calendars and family task coordination are Premium features |
| 5 | [Caddy](../../agents/caddy/README.md) | Hosted messaging assistant; optional iOS/Android management apps | Free to use in public beta (checked 2026-12-29) | Public-beta reliability: verify calendar changes, drafts and bookings before trusting them |
| 6 | [Fambot](../../agents/fambot/README.md) | Family-logistics AI assistant for parents; email/calendar reader with daily text digest. Beta product | Current: free while in beta, $0, no credit card required | Beta product launched September 2026; pricing, limits and features can change before general availability |
| 7 | [Rene](../../agents/rene/README.md) | Hosted messaging personal agent, currently positioned as a personal health/life-planning agent | Free to start, no credit card required (homepage) | Paid pricing, free limits, credits and entitlements are not clearly published on the official website |
| 8 | [Orbits](../../agents/orbits/README.md) | Managed household app plus text/group-chat agent; shared Home and private You spaces | **Homepage offer:** sign up today and use Orbits for free; subscriptions will be introduced for new users later, and people who join today are told Orbits will stay free for them. Conditions and duration of that promise are NOT VERIFIED beyond the homepage wording. | Users must be at least 18 (or legal age in their jurisdiction) under the terms. |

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
