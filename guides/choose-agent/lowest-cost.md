# Choosing an agent for: Lowest documented cost

[All use-case guides](README.md) · [Repository home](../../README.md)

Checked 2027-01-02 against the dated snapshots in [data/agents.json](../../data/agents.json),
covering 57 active agent references (shut-down agents excluded from ranking; Muse itself is the reference subject and is not ranked). Ranking method, stated plainly: keyword match, weighted to each agent's documented type, between this use case and each
agent's documented type, skill names and pricing snapshot in this reference.
It is a shortlist generator, not a benchmark. Confirm pricing and limits on
the official site before paying; anything unconfirmed is marked NOT VERIFIED.

| Rank | Agent | Documented type | Pricing snapshot (first line) | First documented limit |
|---:|---|---|---|---|
| 1 | [Big-AGI](../../agents/big-agi/README.md) | Open-source multi-model AI workspace for experts: switch models mid-chat with your own API keys or local servers, compare models side by side in Beam, and self-host or use the hosted free/Pro tiers | Big-AGI Open (self-host): $0 software cost under MIT — you pay only for your infrastructure and model API usage | Approval caution: before self-hosting for a team, update to v2.2.0 or later and rotate any server-side vendor keys used on versions before 2.1.2, per the project's own security advisory GHSA-ch4v-7g48-395f |
| 2 | [Open Interpreter](../../agents/open-interpreter/README.md) | Open-source terminal coding/computer agent (Apache-2.0 Rust version), provider-agnostic and optimised for low-cost and open-weight models, plus a related desktop workstation app | Terminal agent: $0, Apache-2.0 software; hosted provider usage charged separately, local models avoid per-request fees | Code-execution safety is the central risk: sandboxing reduces but does not remove it, especially under full access or rubber-stamped approvals |
| 3 | [LocalAI](../../agents/localai/README.md) | Self-hosted open-source AI engine and personal/team assistant with saved agents, chats, files and multimodal models on your own hardware behind OpenAI/Anthropic-compatible APIs | Software: $0 — free and open source under MIT; no paid or hosted plan found on the official site or repository (checked 2026-12-30; hosted pricing NOT VERIFIED) | More an engine and platform than a turnkey consumer assistant: setup and model choice are on you |
| 4 | [Ollama](../../agents/ollama/README.md) | Local-first model runtime and assistant backend for running open models on your own machine, with CLI, local API and optional cloud models | Local use: $0 — run models on your own hardware with no subscription (official pricing page, checked 2026-12-29) | Ollama is a model runtime and assistant backend, not a complete personal agent by itself: memory, channels, scheduling and task execution must come from an app or agent framework built on it |
| 5 | [Aider](../../agents/aider/README.md) | Open-source terminal AI pair-programming tool that edits code in a local Git repository using a chosen LLM | Snapshot checked 2026-12-28: Aider itself is free open-source software under Apache-2.0, with no Aider subscription or seat price found on its official site | A capable model is still required: hosted APIs need an account and key, while local models need suitable hardware and context settings |
| 6 | [AnythingLLM](../../agents/anythingllm/README.md) | A local-first, open-source AI workspace for document chat, retrieval-augmented generation, and agents across desktop, self-hosted, and managed-cloud deployments | Snapshot checked 2026-12-28: AnythingLLM Desktop for macOS, Windows, and Linux is free, and the MIT-licensed Docker edition is free to self-host, excluding infrastructure and any external model costs | Hosted Cloud has no built-in LLM and requires a connected local runtime or a cloud-provider API key |
| 7 | [goose](../../agents/goose/README.md) | Open-source local general-purpose AI agent with desktop app, CLI and API, MCP-native and model-agnostic | goose software: $0 under Apache-2.0 | It can run real shell commands: wrong approvals can damage files or leak data; review before allowing |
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
