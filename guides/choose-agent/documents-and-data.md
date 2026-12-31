# Choosing an agent for: Documents and data work

[All use-case guides](README.md) · [Repository home](../../README.md)

Checked 2026-12-31 against the dated snapshots in [data/agents.json](../../data/agents.json),
covering 51 active agent references (shut-down agents excluded from ranking; Muse itself is the reference subject and is not ranked). Ranking method, stated plainly: keyword match, weighted to each agent's documented type, between this use case and each
agent's documented type, skill names and pricing snapshot in this reference.
It is a shortlist generator, not a benchmark. Confirm pricing and limits on
the official site before paying; anything unconfirmed is marked NOT VERIFIED.

| Rank | Agent | Documented type | Pricing snapshot (first line) | First documented limit |
|---:|---|---|---|---|
| 1 | [LocalAI](../../agents/localai/README.md) | Self-hosted open-source AI engine and personal/team assistant with saved agents, chats, files and multimodal models on your own hardware behind OpenAI/Anthropic-compatible APIs | Software: $0 — free and open source under MIT; no paid or hosted plan found on the official site or repository (checked 2026-12-30; hosted pricing NOT VERIFIED) | More an engine and platform than a turnkey consumer assistant: setup and model choice are on you |
| 2 | [AnythingLLM](../../agents/anythingllm/README.md) | A local-first, open-source AI workspace for document chat, retrieval-augmented generation, and agents across desktop, self-hosted, and managed-cloud deployments | Snapshot checked 2026-12-28: AnythingLLM Desktop for macOS, Windows, and Linux is free, and the MIT-licensed Docker edition is free to self-host, excluding infrastructure and any external model costs | Hosted Cloud has no built-in LLM and requires a connected local runtime or a cloud-provider API key |
| 3 | [Personal.ai](../../agents/personal-ai/README.md) | Identity-bound AI memory and personal-intelligence platform: a personal model trained on your own messages and documents, now positioned mainly as MODEL-4 infrastructure for telecom operators | Official pricing page published no consumer plans or prices in the latest available copy (crawled 2026-12-17; live status NOT VERIFIED on 2026-12-31); MODEL-4 pricing is sales-led and current terms are NOT VERIFIED | No transparent self-serve pricing: the official pricing page publishes no consumer plans; buying is sales-led |
| 4 | [Open WebUI](../../agents/open-webui/README.md) | Self-hosted AI assistant platform and chat interface for local and cloud models, with knowledge bases, tools and multi-user controls | Self-hosted standard use: $0 — free for unlimited end users with original Open WebUI branding intact; you pay only for your server and any model APIs you connect | Not OSI open source since v0.6.6: the branding clause restricts rebranding above 50 users without an enterprise licence; do not describe it as plain BSD-3 or MIT |
| 5 | [Ollama](../../agents/ollama/README.md) | Local-first model runtime and assistant backend for running open models on your own machine, with CLI, local API and optional cloud models | Local use: $0 — run models on your own hardware with no subscription (official pricing page, checked 2026-12-29) | Ollama is a model runtime and assistant backend, not a complete personal agent by itself: memory, channels, scheduling and task execution must come from an app or agent framework built on it |
| 6 | [Bee](../../agents/bee/README.md) | Wearable personal AI (Frontier wristband/clip and Eclipse phone attachment) that transcribes conversations in real time and builds searchable memory, summaries, insights and to-dos | Bee Basic: free with device — conversation summaries, 14 days of history | Recording-consent law is your responsibility; bystanders may not notice the LED in two-party-consent jurisdictions |
| 7 | [Delphi](../../agents/delphi/README.md) | Hosted Digital Mind: an expert digital twin and public knowledge network reached by chat and voice | Free: $0; 1M training words, network chat/voice, Discover, Insights, 40+ languages | Primarily an audience-facing representation of a person, not a general task-performing personal assistant |
| 8 | [goose](../../agents/goose/README.md) | Open-source local general-purpose AI agent with desktop app, CLI and API, MCP-native and model-agnostic | goose software: $0 under Apache-2.0 | It can run real shell commands: wrong approvals can damage files or leak data; review before allowing |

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
