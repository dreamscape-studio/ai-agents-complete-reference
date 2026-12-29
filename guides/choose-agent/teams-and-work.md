# Choosing an agent for: Teams and workplace

[All use-case guides](README.md) · [Repository home](../../README.md)

Checked 2026-12-29 against the dated snapshots in [data/agents.json](../../data/agents.json),
covering 45 active agent references (shut-down agents excluded from ranking). Ranking method, stated plainly: keyword match between this use case and each
agent's documented type, skill names and pricing snapshot in this reference.
It is a shortlist generator, not a benchmark. Confirm pricing and limits on
the official site before paying; anything unconfirmed is marked NOT VERIFIED.

| Rank | Agent | Documented type | Pricing snapshot (first line) | First documented limit |
|---:|---|---|---|---|
| 1 | [Lindy](../../agents/lindy/README.md) | Hosted AI teammate / AI employee for individuals and teams, centred on Slack and connected work tools | Official pages conflicted on 2026-12-25 — verify in workspace Billing before purchase | Per-active-user billing grows quickly because anyone using Lindy in Slack takes a seat |
| 2 | [Open Interpreter](../../agents/open-interpreter/README.md) | Open-source terminal coding/computer agent (Apache-2.0 Rust version), provider-agnostic and optimised for low-cost and open-weight models, plus a related desktop workstation app | Terminal agent: $0, Apache-2.0 software; hosted provider usage charged separately, local models avoid per-request fees | Code-execution safety is the central risk: sandboxing reduces but does not remove it, especially under full access or rubber-stamped approvals |
| 3 | [AnythingLLM](../../agents/anythingllm/README.md) | A local-first, open-source AI workspace for document chat, retrieval-augmented generation, and agents across desktop, self-hosted, and managed-cloud deployments | Snapshot checked 2026-12-28: AnythingLLM Desktop for macOS, Windows, and Linux is free, and the MIT-licensed Docker edition is free to self-host, excluding infrastructure and any external model costs | Hosted Cloud has no built-in LLM and requires a connected local runtime or a cloud-provider API key |
| 4 | [Comma](../../agents/comma/README.md) | Hosted or self-hosted open-source personal/work agent (AGPL-3.0) organised around persistent tasks | Free: $0/month; unlimited chat on the included free model; bring your own key for advanced models | Hosted models, background tasks, cloud-computer runtime and storage consume credits; heavy use can exhaust a plan |
| 5 | [Town](../../agents/town/README.md) | Hosted work-focused personal assistant/agent, one per user, with team plans | Free: $0 forever, no card; 30 chat messages/month, weekly morning briefing, 7-day Pro trial on signup | Credit metering makes real monthly cost hard to predict; per-task credit cost is not published in sources checked |
| 6 | [Ask Proxy](../../agents/ask-proxy/README.md) | Hosted SMS/text personal agent; personal and work versions | Personal: $29/month billed annually ($348/year), unlimited texting and proactive support (checked 2026-12-29) | NOT VERIFIED |
| 7 | [Fyxer](../../agents/fyxer/README.md) | Hosted AI assistant across email, chat, calendar, and meetings; works inside Gmail/Outlook rather than replacing them | Free: $0, 400 credits/month, 3 personal Spaces; metered actions pause when credits run out (checked 2026-12-29) | NOT VERIFIED |
| 8 | [Delphi](../../agents/delphi/README.md) | Hosted Digital Mind: an expert digital twin and public knowledge network reached by chat and voice | Free: $0; 1M training words, network chat/voice, Discover, Insights, 40+ languages | Primarily an audience-facing representation of a person, not a general task-performing personal assistant |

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
