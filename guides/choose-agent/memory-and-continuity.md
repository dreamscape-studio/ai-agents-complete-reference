# Choosing an agent for: Memory and continuity

[All use-case guides](README.md) · [Repository home](../../README.md)

Checked 2026-12-28 against the dated snapshots in [data/agents.json](../../data/agents.json),
covering all 43 agent references. Ranking method, stated plainly: keyword match between this use case and each
agent's documented type, skill names and pricing snapshot in this reference.
It is a shortlist generator, not a benchmark. Confirm pricing and limits on
the official site before paying; anything unconfirmed is marked NOT VERIFIED.

| Rank | Agent | Documented type | Pricing snapshot (first line) | First documented limit |
|---:|---|---|---|---|
| 1 | [Personal.ai](../../agents/personal-ai/README.md) | Identity-bound AI memory and personal-intelligence platform: a personal model trained on your own messages and documents, now positioned mainly as MODEL-4 infrastructure for telecom operators | Official pricing page: no plans, prices, free tier or billing periods published; MODEL-4 is deployed on the operator's network under one scoped agreement | No transparent self-serve pricing: the official pricing page publishes no consumer plans; buying is sales-led |
| 2 | [Leon](../../agents/leon/README.md) | Open-source, self-hosted personal AI assistant with its own agent loop (MIT) | Leon software: $0, open source under MIT | Leon Desktop 2.0 is explicitly pre-alpha; interfaces and behaviour may change |
| 3 | [Comma](../../agents/comma/README.md) | Hosted or self-hosted open-source personal/work agent (AGPL-3.0) organised around persistent tasks | Free: $0/month; unlimited chat on the included free model; bring your own key for advanced models | Hosted models, background tasks, cloud-computer runtime and storage consume credits; heavy use can exhaust a plan |
| 4 | [Folk](../../agents/folk/README.md) | Hosted messaging-native personal agent with characters, memory, skills, and a private cloud computer / sandbox per account (some accounts, per privacy policy) | NOT VERIFIED — no pricing snapshot recorded | NOT VERIFIED |
| 5 | [LM Studio](../../agents/lm-studio/README.md) | Free proprietary desktop app for macOS, Windows and Linux to download, chat with and serve open-weight LLMs locally, plus headless daemon, CLI and SDKs | LM Studio app + llmster (local): $0, free for personal and work use since 2025-07-08; you supply the hardware | Proprietary app: GUI and llmster runtime are closed-source; only CLI, SDKs and MLX engine are MIT |
| 6 | [Tomo](../../agents/tomo/README.md) | Closed cloud personal AI in iMessage/texts plus companion iOS app | NOT VERIFIED — no pricing snapshot recorded | NOT VERIFIED |
| 7 | [Ask Proxy](../../agents/ask-proxy/README.md) | Hosted SMS/text personal agent; personal and work versions | NOT VERIFIED — no pricing snapshot recorded | NOT VERIFIED |
| 8 | [Doti](../../agents/doti/README.md) | Hosted, messaging-first personal AI agent; individual consumers, 18+ | NOT VERIFIED — no pricing snapshot recorded | 18 or older; individual consumers only. |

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
