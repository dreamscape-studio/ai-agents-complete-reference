# LM Studio — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-27. Not affiliated with LM Studio or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## What it is

LM Studio is a desktop application for developing and experimenting with large language models locally: search and download open-weight models from Hugging Face, chat in a graphical interface, chat with local documents offline, and serve models to other apps through a local API server. Inference runs on-device via llama.cpp (GGUF) and, on Apple Silicon, Apple's MLX engine. Since July 2025 the app is free for home and work use; paid tiers belong to the separate Bionic agent app and its hosted cloud models.

| Field | Detail |
|---|---|
| Official name | LM Studio |
| Maker | Element Labs, Inc. (founded by Yagil Burowski) |
| Type | Free proprietary desktop app for macOS, Windows and Linux to download, chat with and serve open-weight LLMs locally, plus headless daemon, CLI and SDKs |
| GitHub repository | Desktop app is proprietary; official org lmstudio-ai open-source components measured 2026-12-30: lms CLI 5,538 stars, lmstudio-js 1,832, mlx-engine 1,218, lmstudio-python 899, all MIT |
| Checked | 2026-12-27 |

## Documented capabilities at a glance

- Search, download and manage open-weight models from Hugging Face with hardware-fit guidance
- Graphical chat with local models, vision input with compatible models, multi-model comparison
- Chat with local documents entirely offline (built-in RAG)
- Local API server on localhost:1234: OpenAI-compatible, Anthropic-compatible /v1/messages and native REST endpoints
- Tool use / function calling and structured JSON-schema output through APIs and SDKs
- MCP host via mcp.json with per-tool-call confirmation dialogs
- TypeScript plugins and shareable presets/per-model defaults via the LM Studio Hub
- lms CLI for downloading, loading and listing models and managing the server
- llmster headless daemon running the core as a background service without a GUI
- MIT TypeScript and Python SDKs with agentic tool use; parallel requests, continuous batching and speculative decoding

Full list with workflow patterns: [capabilities.md](capabilities.md).

## Strengths

- Easiest on-ramp to local LLMs: polished GUI, no account or API key for local use
- Fully offline local inference, free at home and work since 2025-07-08, no per-token fees
- OpenAI- and Anthropic-compatible local endpoints: existing tools switch by changing a base URL
- Strong Apple Silicon support via MLX alongside llama.cpp/GGUF, plus headless daemon and SDKs

## Honest limits

- Proprietary app: GUI and llmster runtime are closed-source; only CLI, SDKs and MLX engine are MIT
- Hardware-bound quality and speed: small local models are far weaker than frontier cloud models at tool calling and long-context reasoning
- macOS requires Apple Silicon; Windows needs AVX2 with 16GB+ RAM recommended; Linux ships as AppImage
- A model runner/workbench, not a full autonomous agent by itself; untrusted MCP servers can run arbitrary code
- No built-in cloud fallback in the core app; hosted models, web search and team features need the separate Bionic app and paid tiers

Full pricing and limits: [pricing-and-limits.md](pricing-and-limits.md).

## In this section

- [Capabilities](capabilities.md) — documented capabilities and how to delegate well
- [Channels and integrations](channels-and-integrations.md) — where it lives and what it connects to
- [Pricing and limits](pricing-and-limits.md) — published prices on 2026-12-27 and documented limits
- [Getting started](getting-started.md) — a safe first-week plan
- [Prompts](prompts.md) — original ready-to-copy prompts for LM Studio
- [Templates](templates.md) — original delegation and review templates
- [Checklists](checklists.md) — original checklists before, during and after delegation
- [Safety and privacy](safety-and-privacy.md) — trust boundary, approvals and data hygiene
- [Sources](sources.md) — official links and sources checked

## Expanded reference library

Original, LM Studio-specific material: 933 files in total — 10 overview pages, 66 category indexes and 857 library items. Illustrative examples and case studies are labelled as such; unconfirmed claims are marked NOT VERIFIED.

| Category | Items |
|---|---:|
| [skills](skills/README.md) | 80 |
| [prompts](prompts/README.md) | 60 |
| [templates](templates/README.md) | 60 |
| [examples](examples/README.md) | 26 |
| [checklists](checklists/README.md) | 26 |
| [glossaries](glossaries/README.md) | 8 |
| [decision-trees](decision-trees/README.md) | 8 |
| [rubrics](rubrics/README.md) | 8 |
| [playbooks](playbooks/README.md) | 18 |
| [case-studies](case-studies/README.md) | 6 |
| [comparisons](comparisons/README.md) | 6 |
| [troubleshooting](troubleshooting/README.md) | 18 |
| [message-packs](message-packs/README.md) | 6 |
| [study-plans](study-plans/README.md) | 5 |
| [interview-kits](interview-kits/README.md) | 5 |
| [worksheets](worksheets/README.md) | 8 |
| [workflows](workflows/README.md) | 15 |
| [integrations](integrations/README.md) | 12 |
| [automations](automations/README.md) | 12 |
| [evaluations](evaluations/README.md) | 10 |
| [migration-guides](migration-guides/README.md) | 8 |
| [accessibility](accessibility/README.md) | 8 |
| [localization](localization/README.md) | 8 |
| [security-audits](security-audits/README.md) | 10 |
| [cost-models](cost-models/README.md) | 8 |
| [failure-modes](failure-modes/README.md) | 10 |
| [user-journeys](user-journeys/README.md) | 10 |
| [data-exports](data-exports/README.md) | 8 |
| [scripts](scripts/README.md) | 20 |
| [bundles](bundles/README.md) | 10 |
| [benchmarks](benchmarks/README.md) | 10 |
| [governance](governance/README.md) | 10 |
| [onboarding](onboarding/README.md) | 10 |
| [support](support/README.md) | 10 |
| [research-methods](research-methods/README.md) | 10 |
| [quality-assurance](quality-assurance/README.md) | 10 |
| [community](community/README.md) | 10 |
| [lifecycle](lifecycle/README.md) | 10 |
| [memory-design](memory-design/README.md) | 10 |
| [voice-interaction](voice-interaction/README.md) | 10 |
| [privacy-controls](privacy-controls/README.md) | 10 |
| [decision-support](decision-support/README.md) | 10 |
| [tool-use-design](tool-use-design/README.md) | 10 |
| [human-handoff](human-handoff/README.md) | 10 |
| [reliability-engineering](reliability-engineering/README.md) | 10 |
| [knowledge-management](knowledge-management/README.md) | 10 |
| [context-engineering](context-engineering/README.md) | 10 |
| [multi-agent-coordination](multi-agent-coordination/README.md) | 10 |
| [personalization-design](personalization-design/README.md) | 10 |
| [notification-design](notification-design/README.md) | 10 |

| [scheduling-and-reminders](scheduling-and-reminders/README.md) | 10 |

| [file-and-document-handling](file-and-document-handling/README.md) | 10 |

| [media-and-multimodal](media-and-multimodal/README.md) | 10 |

| [device-and-platform-use](device-and-platform-use/README.md) | 10 |

| [search-and-retrieval](search-and-retrieval/README.md) | 10 |

| [task-and-goal-management](task-and-goal-management/README.md) | 10 |

| [email-and-inbox-workflows](email-and-inbox-workflows/README.md) | 10 |

| [writing-and-creativity](writing-and-creativity/README.md) | 10 |

| [coding-and-development](coding-and-development/README.md) | 10 |

| [learning-and-education](learning-and-education/README.md) | 10 |

| [finance-and-budgeting](finance-and-budgeting/README.md) | 10 |

| [travel-and-local-discovery](travel-and-local-discovery/README.md) | 10 |

| [health-and-wellbeing](health-and-wellbeing/README.md) | 10 |
| [home-and-family](home-and-family/README.md) | 10 |
| [shopping-and-errands](shopping-and-errands/README.md) | 10 |
| [social-and-community](social-and-community/README.md) | 10 |

Measured counts: recount with `find agents/lm-studio -type f | wc -l` from the repository root.

## Official links

- [LM Studio pricing](https://lmstudio.ai/pricing)
- [LM Studio vs llmster vs lms](https://lmstudio.ai/docs/app/basics/lmstudio-vs-llmster-vs-lms)
- [Free for work announcement](https://lmstudio.ai/blog/free-for-work)
- [LM Studio on GitHub](https://github.com/lmstudio-ai)
