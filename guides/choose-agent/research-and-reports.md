# Choosing an agent for: Research and reports

[All use-case guides](README.md) · [Repository home](../../README.md)

Checked 2026-12-29 against the dated snapshots in [data/agents.json](../../data/agents.json),
covering 45 active agent references (shut-down agents excluded from ranking). Ranking method, stated plainly: keyword match between this use case and each
agent's documented type, skill names and pricing snapshot in this reference.
It is a shortlist generator, not a benchmark. Confirm pricing and limits on
the official site before paying; anything unconfirmed is marked NOT VERIFIED.

| Rank | Agent | Documented type | Pricing snapshot (first line) | First documented limit |
|---:|---|---|---|---|
| 1 | [Khoj](../../agents/khoj/README.md) | Self-hosted open-source personal AI second brain over your documents and the web, with custom agents and scheduled automations | Self-hosted software: $0 licence fee under AGPL-3.0 | Maintenance mode: only bug fixes and targeted high-value features; successor project is Pipali |
| 2 | [Jan](../../agents/jan/README.md) | Open-source local-first desktop AI assistant and model runner (Apache-2.0) | Jan desktop app: $0, open source; no paid desktop tier verified | Local quality and speed are bounded by RAM, GPU, storage and quantisation; README guidance: 8GB RAM for 3B models, 16GB for 7B, 32GB for 13B on macOS |
| 3 | [Manus](../../agents/manus/README.md) | Hosted general-purpose autonomous task agent with cloud computer/sandbox, desktop app and API | Free: $0/month; 300 credits/day, Manus 2.0 Lite, 3 tasks at once, 2 automations | Credit system with no fixed published per-task price; cost predictability is weak |
| 4 | [AnythingLLM](../../agents/anythingllm/README.md) | A local-first, open-source AI workspace for document chat, retrieval-augmented generation, and agents across desktop, self-hosted, and managed-cloud deployments | Snapshot checked 2026-12-28: AnythingLLM Desktop for macOS, Windows, and Linux is free, and the MIT-licensed Docker edition is free to self-host, excluding infrastructure and any external model costs | Hosted Cloud has no built-in LLM and requires a connected local runtime or a cloud-provider API key |
| 5 | [Doti](../../agents/doti/README.md) | Hosted, messaging-first personal AI agent; individual consumers, 18+ | Free 7-day trial; a trial, not a free tier (checked 2026-12-29) | 18 or older; individual consumers only. |
| 6 | [Leon](../../agents/leon/README.md) | Open-source, self-hosted personal AI assistant with its own agent loop (MIT) | Leon software: $0, open source under MIT | Leon Desktop 2.0 is explicitly pre-alpha; interfaces and behaviour may change |
| 7 | [OpenAI dots](../../agents/openai-dots/README.md) | Hosted always-on personal agent inside ChatGPT, with its own cloud computer and browser | Dots are not sold standalone; one dot is included with ChatGPT Plus at $20/month billed monthly, 18+ in supported regions, rollout may not have reached every eligible account (checked 2026-12-29) | NOT VERIFIED |
| 8 | [Gemini Spark](../../agents/gemini-spark/README.md) | Managed cloud personal agent inside the Gemini app (mobile, Mac, web) | Tasks in Gemini (successor to Gemini Spark) is free of charge; Google stated on 2026-12-14 that everyday tasks were already free in 190+ countries (checked 2026-12-29) | Up to 15 tasks running at a given time; a schedule will not run while 15 are already running. |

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
