# Choosing an agent for: Phone and messaging agents

[All use-case guides](README.md) · [Repository home](../../README.md)

Checked 2026-12-28 against the dated snapshots in [data/agents.json](../../data/agents.json),
covering all 43 agent references. Ranking method, stated plainly: keyword match between this use case and each
agent's documented type, skill names and pricing snapshot in this reference.
It is a shortlist generator, not a benchmark. Confirm pricing and limits on
the official site before paying; anything unconfirmed is marked NOT VERIFIED.

| Rank | Agent | Documented type | Pricing snapshot (first line) | First documented limit |
|---:|---|---|---|---|
| 1 | [Doti](../../agents/doti/README.md) | Hosted, messaging-first personal AI agent; individual consumers, 18+ | NOT VERIFIED — no pricing snapshot recorded | 18 or older; individual consumers only. |
| 2 | [Ask Proxy](../../agents/ask-proxy/README.md) | Hosted SMS/text personal agent; personal and work versions | NOT VERIFIED — no pricing snapshot recorded | NOT VERIFIED |
| 3 | [Instinct](../../agents/instinct/README.md) | Closed cloud personal assistant, text and phone first | Currently $0: Instinct's terms (revised 2026-11-17) state it is available without charge at present | Access has been invite/waitlist controlled; general availability is NOT VERIFIED |
| 4 | [Orbits](../../agents/orbits/README.md) | Managed household app plus text/group-chat agent; shared Home and private You spaces | **Homepage offer:** sign up today and use Orbits for free; subscriptions will be introduced for new users later, and people who join today are told Orbits will stay free for them. Conditions and duration of that promise are NOT VERIFIED beyond the homepage wording. | Users must be at least 18 (or legal age in their jurisdiction) under the terms. |
| 5 | [Aider](../../agents/aider/README.md) | Open-source terminal AI pair-programming tool that edits code in a local Git repository using a chosen LLM | Snapshot checked 2026-12-28: Aider itself is free open-source software under Apache-2.0, with no Aider subscription or seat price found on its official site | A capable model is still required: hosted APIs need an account and key, while local models need suitable hardware and context settings |
| 6 | [Poke](../../agents/poke/README.md) | Hosted messaging-native personal assistant; no separate app required for the core experience | Free: $0/month, no credit card; connect apps/email/calendar; small usage allowance, then a lighter mode until refill | Free/Pro allowances are not published as exact numeric quotas; after the allowance Poke continues in a lighter/slower mode |
| 7 | [Martin](../../agents/martin/README.md) | Personal AI assistant / executive-assistant style agent for one individual, reachable across communication channels | Basic: $21/month billed yearly or $35/month billed monthly — basic models, limited proactive actions, 2 tasks at a time | No free plan; Basic limited to 2 tasks at a time, limited proactive actions, basic models |
| 8 | [rabbit OS3](../../agents/rabbit-os3/README.md) | Cloud-coordinated agentic operating system / personal agent platform across web, desktop, messaging, connected computers and optional r1 hardware | New accounts: one-time free rabbit-hosted usage plus 30 free phone minutes, no card/key required | High-privilege local agent: terminal/file/app control is powerful and risky, especially in full-access modes |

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
