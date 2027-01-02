# Choosing an agent for: Email and inbox management

[All use-case guides](README.md) · [Repository home](../../README.md)

Checked 2027-01-02 against the dated snapshots in [data/agents.json](../../data/agents.json),
covering 57 active agent references (shut-down agents excluded from ranking; Muse itself is the reference subject and is not ranked). Ranking method, stated plainly: keyword match, weighted to each agent's documented type, between this use case and each
agent's documented type, skill names and pricing snapshot in this reference.
It is a shortlist generator, not a benchmark. Confirm pricing and limits on
the official site before paying; anything unconfirmed is marked NOT VERIFIED.

| Rank | Agent | Documented type | Pricing snapshot (first line) | First documented limit |
|---:|---|---|---|---|
| 1 | [Fyxer](../../agents/fyxer/README.md) | Hosted AI assistant across email, chat, calendar, and meetings; works inside Gmail/Outlook rather than replacing them | Free: $0, 400 credits/month, 3 personal Spaces; metered actions pause when credits run out (checked 2026-12-29) | Shared/group mailboxes (info@, sales@, Microsoft 365 shared mailboxes, Google Groups) are not supported; it connects to one person's inbox and calendar |
| 2 | [Boardy](../../agents/boardy/README.md) | Closed AI introduction service reached by message, email, and optional call; no public product API found (NOT VERIFIED as a formal statement — no official API/SDK page was found on 2026-12-25) | Free: talking to Boardy and receiving introductions cost nothing (checked 2026-12-29) | You do not browse profiles or pick matches; Boardy decides fit, and the right person may not be in its network yet |
| 3 | [Fambot](../../agents/fambot/README.md) | Family-logistics AI assistant for parents; email/calendar reader with daily text digest. Beta product | Current: free while in beta, $0, no credit card required | Beta product launched September 2026; pricing, limits and features can change before general availability |
| 4 | [Personal.ai](../../agents/personal-ai/README.md) | Identity-bound AI memory and personal-intelligence platform: a personal model trained on your own messages and documents, now positioned mainly as MODEL-4 infrastructure for telecom operators | Official pricing page published no consumer plans or prices in the latest available copy (crawled 2026-12-17; live status NOT VERIFIED on 2026-12-31); MODEL-4 pricing is sales-led and current terms are NOT VERIFIED | No transparent self-serve pricing: the official pricing page publishes no consumer plans; buying is sales-led |
| 5 | [Caddy](../../agents/caddy/README.md) | Hosted messaging assistant; optional iOS/Android management apps | Free to use in public beta (checked 2026-12-29) | Public-beta reliability: verify calendar changes, drafts and bookings before trusting them |
| 6 | [Martin](../../agents/martin/README.md) | Personal AI assistant / executive-assistant style agent for one individual, reachable across communication channels | Basic: $21/month billed yearly or $35/month billed monthly — basic models, limited proactive actions, 2 tasks at a time | No free plan; Basic limited to 2 tasks at a time, limited proactive actions, basic models |
| 7 | [Poke](../../agents/poke/README.md) | Hosted messaging-native personal assistant; no separate app required for the core experience | Free: $0/month, no credit card; connect apps/email/calendar; small usage allowance, then a lighter mode until refill | Free/Pro allowances are not published as exact numeric quotas; after the allowance Poke continues in a lighter/slower mode |
| 8 | [PrivateGPT](../../agents/privategpt/README.md) | Open-source private AI API layer for local models: document ingestion, retrieval with citations (RAG), tools, MCP connectors and database/CSV access behind a Claude-style messages API — a developer backend, not a general-purpose assistant | PrivateGPT open source: $0 software cost under Apache-2.0 — you pay for hardware/hosting and the local models you run | Approval caution: approve it only for its narrow scope — private document Q&A/RAG backends; it is not a general assistant, has no consumer app, and the workbench UI is a demonstrator, not the product |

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
