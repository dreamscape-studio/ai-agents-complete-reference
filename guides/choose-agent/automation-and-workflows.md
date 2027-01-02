# Choosing an agent for: Automation and workflows

[All use-case guides](README.md) · [Repository home](../../README.md)

Checked 2027-01-02 against the dated snapshots in [data/agents.json](../../data/agents.json),
covering 57 active agent references (shut-down agents excluded from ranking; Muse itself is the reference subject and is not ranked). Ranking method, stated plainly: keyword match, weighted to each agent's documented type, between this use case and each
agent's documented type, skill names and pricing snapshot in this reference.
It is a shortlist generator, not a benchmark. Confirm pricing and limits on
the official site before paying; anything unconfirmed is marked NOT VERIFIED.

| Rank | Agent | Documented type | Pricing snapshot (first line) | First documented limit |
|---:|---|---|---|---|
| 1 | [Manus](../../agents/manus/README.md) | Hosted general-purpose autonomous task agent with cloud computer/sandbox, desktop app and API | Free: $0/month; 300 credits/day, Manus 2.0 Lite, 3 tasks at once, 2 automations | Credit system with no fixed published per-task price; cost predictability is weak |
| 2 | [AutoGPT](../../agents/autogpt/README.md) | Hosted and self-hostable AI-agent platform: specialist AI Experts coordinated by Otto, plus a visual block workflow builder for repeatable agent workflows | Self-hosted: $0 software cost to run yourself — you supply infrastructure and model access and pay those costs (checked 2027-01-02) | Approval caution: Experts can act through connected apps — set per-Expert account access and spending caps before scheduling anything unattended |
| 3 | [Reclaim](../../agents/reclaim/README.md) | AI calendar and scheduling assistant layered on Google Calendar or Outlook that auto-schedules focus time, habits, tasks, buffers and smart meetings by priority | Lite: free forever, 1 user — 1-week scheduling range, up to 2 connected calendars, 1 Scheduling Link, 1 Habit, Google Tasks | Auto-rescheduling can move flexible events unexpectedly without locking settings; review moves weekly |
| 4 | [Letta](../../agents/letta/README.md) | Stateful, self-improving personal-agent harness with persistent memory and identity, proactive schedules and messaging channels, hosted or fully local/self-hosted | Free: $0/month, up to 3 stateful agents, 5 MiB per memory repository, bring your own API keys or coding plan, credits purchasable (official docs pricing, checked 2026-12-30) | Developer-first surface: no no-code builder, and the connector catalog is narrow (messaging plus GitHub mainly) |
| 5 | [Comma](../../agents/comma/README.md) | Hosted or self-hosted open-source personal/work agent (AGPL-3.0) organised around persistent tasks | Free: $0/month; unlimited chat on the included free model; bring your own key for advanced models | Hosted models, background tasks, cloud-computer runtime and storage consume credits; heavy use can exhaust a plan |
| 6 | [rabbit OS3](../../agents/rabbit-os3/README.md) | Cloud-coordinated agentic operating system / personal agent platform across web, desktop, messaging, connected computers and optional r1 hardware | New accounts: one-time free rabbit-hosted usage plus 30 free phone minutes, no card/key required | High-privilege local agent: terminal/file/app control is powerful and risky, especially in full-access modes |
| 7 | [Rene](../../agents/rene/README.md) | Hosted messaging personal agent, currently positioned as a personal health/life-planning agent | Free to start, no credit card required (homepage) | Paid pricing, free limits, credits and entitlements are not clearly published on the official website |
| 8 | [LocalAI](../../agents/localai/README.md) | Self-hosted open-source AI engine and personal/team assistant with saved agents, chats, files and multimodal models on your own hardware behind OpenAI/Anthropic-compatible APIs | Software: $0 — free and open source under MIT; no paid or hosted plan found on the official site or repository (checked 2026-12-30; hosted pricing NOT VERIFIED) | More an engine and platform than a turnkey consumer assistant: setup and model choice are on you |
| 9 | [Hark Pro](../../agents/hark-pro/README.md) | Closed cloud personal-agent app with a cloud computer-use agent (Handoff) | Hark Pro: $0/month, all features, unpublished usage cap | Usage limits are described only as multiples, not concrete quotas |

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
