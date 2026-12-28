# Choosing an agent for: Documents and data work

[All use-case guides](README.md) · [Repository home](../../README.md)

Checked 2026-12-28 against the dated snapshots in [data/agents.json](../../data/agents.json),
covering all 43 agent references. Ranking method, stated plainly: keyword match between this use case and each
agent's documented type, skill names and pricing snapshot in this reference.
It is a shortlist generator, not a benchmark. Confirm pricing and limits on
the official site before paying; anything unconfirmed is marked NOT VERIFIED.

| Rank | Agent | Documented type | Pricing snapshot (first line) | First documented limit |
|---:|---|---|---|---|
| 1 | [Aider](../../agents/aider/README.md) | Open-source terminal AI pair-programming tool that edits code in a local Git repository using a chosen LLM | Snapshot checked 2026-12-28: Aider itself is free open-source software under Apache-2.0, with no Aider subscription or seat price found on its official site | A capable model is still required: hosted APIs need an account and key, while local models need suitable hardware and context settings |
| 2 | [LM Studio](../../agents/lm-studio/README.md) | Free proprietary desktop app for macOS, Windows and Linux to download, chat with and serve open-weight LLMs locally, plus headless daemon, CLI and SDKs | LM Studio app + llmster (local): $0, free for personal and work use since 2025-07-08; you supply the hardware | Proprietary app: GUI and llmster runtime are closed-source; only CLI, SDKs and MLX engine are MIT |
| 3 | [Open Interpreter](../../agents/open-interpreter/README.md) | Open-source terminal coding/computer agent (Apache-2.0 Rust version), provider-agnostic and optimised for low-cost and open-weight models, plus a related desktop workstation app | Terminal agent: $0, Apache-2.0 software; hosted provider usage charged separately, local models avoid per-request fees | Code-execution safety is the central risk: sandboxing reduces but does not remove it, especially under full access or rubber-stamped approvals |
| 4 | [Manus](../../agents/manus/README.md) | Hosted general-purpose autonomous task agent with cloud computer/sandbox, desktop app and API | Free: $0/month; 300 credits/day, Manus 2.0 Lite, 3 tasks at once, 2 automations | Credit system with no fixed published per-task price; cost predictability is weak |
| 5 | [Genspark](../../agents/genspark/README.md) | General-purpose AI workspace / multi-agent productivity platform | Free: $0 — 100 credits/day up to a lifetime free-credit allowance, 1 GB AI Drive, limited models/agents, Speakly 4,000 words/week | Credit system is complex: task costs vary, flagship models/media use credits, Free Quota is capped weekly, fair-use limits apply |
| 6 | [goose](../../agents/goose/README.md) | Open-source local general-purpose AI agent with desktop app, CLI and API, MCP-native and model-agnostic | goose software: $0 under Apache-2.0 | It can run real shell commands: wrong approvals can damage files or leak data; review before allowing |
| 7 | [GPT4All](../../agents/gpt4all/README.md) | Free MIT-licensed desktop app, Python SDK and local inference ecosystem for running open-weight LLMs on consumer hardware | Snapshot checked 2026-12-28: GPT4All desktop app is free and open source, with no subscription fees or API charges stated on Nomic's official GPT4All page | Maintenance appears frozen: latest release v3.10.0 was in February 2025 and the main branch last pushed 2025-05-27; a reported non-maintained maintenance mode statement is NOT VERIFIED from a primary Nomic notice on the official download page |
| 8 | [Jan](../../agents/jan/README.md) | Open-source local-first desktop AI assistant and model runner (Apache-2.0) | Jan desktop app: $0, open source; no paid desktop tier verified | Local quality and speed are bounded by RAM, GPU, storage and quantisation; README guidance: 8GB RAM for 3B models, 16GB for 7B, 32GB for 13B on macOS |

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
