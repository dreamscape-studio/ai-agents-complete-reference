# Ollama — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-29. Not affiliated with Ollama or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## What it is

Run open models locally on macOS, Windows and Linux, or use larger cloud models through the same CLI and API — a local-first personal AI runtime and assistant backend. Licence: MIT License for the Ollama software (GitHub API licence: MIT, measured 2026-12-30); each downloaded model keeps its own upstream licence. Platforms: macOS, Windows, Linux, Docker, REST API, Python SDK, JavaScript SDK, Ollama Cloud (hosted API). Channels: Desktop app, CLI, Local HTTP API, Hosted cloud API, Coding-agent integrations (Claude Code, Codex, OpenCode). Safety notes: Local runs keep prompts on the user's machine by default. Cloud docs state prompts/responses are not used to train models Local API should stay on localhost unless authenticated and proxied Each model has its own licence and safety behaviour; Ollama does not guarantee model outputs

| Field | Detail |
|---|---|
| Official name | Ollama |
| Maker | Ollama |
| Type | Local-first model runtime and assistant backend for running open models on your own machine, with CLI, local API and optional cloud models |
| GitHub repository | https://github.com/ollama/ollama — 191,998 stars and 20,030 forks, measured 2026-12-31; licence: MIT License for the Ollama software (GitHub API licence: MIT, measured 2026-12-31); each downloaded model keeps its own upstream licence |
| Checked | 2026-12-29 |

## Documented capabilities at a glance

- Local model runtime and chat on macOS, Windows and Linux, plus a Docker image, for open-weight models pulled from the Ollama library
- Command-line workflow to pull, run, list, show, copy, create and remove models, including customised models built from a Modelfile
- Local REST API on localhost port 11434 for chat, generation, embeddings and model management
- OpenAI-compatible API subset and Anthropic Messages API subset so existing clients and coding agents can point at local or cloud models
- Tool calling (function calling), including parallel and multi-turn agent loops, with compatible models
- Structured outputs enforcing a JSON schema on local model responses (cloud models currently do not support structured outputs, per official docs)
- Vision input with compatible multimodal models, accepting images alongside text in CLI, API and SDKs
- Text embeddings via the embed API for semantic search, retrieval and RAG pipelines built by the user
- Thinking controls with compatible reasoning models, and streaming responses in CLI, API and SDKs
- Official Python and JavaScript libraries for building personal assistants and automations on local or cloud models

Full list with workflow patterns: [capabilities.md](capabilities.md).

## Strengths

- Defensible personal-agent reference in the same class as GPT4All, LM Studio and Jan already in this repository: it is the local engine many personal assistants run on, with its own app, CLI, API and optional cloud
- MIT-licensed and free for unlimited local use, so prompts and data can stay on the user's machine with no per-token charge
- Very large adoption measured 2026-12-30: 191,890 GitHub stars and 20,011 forks for ollama/ollama, pushed the same day
- One interface spans local and cloud models, OpenAI- and Anthropic-compatible clients, and coding-agent launches, reducing glue code for a personal stack

## Honest limits

- Ollama is a model runtime and assistant backend, not a complete personal agent by itself: memory, channels, scheduling and task execution must come from an app or agent framework built on it
- Local quality and speed are bounded by the user's RAM, VRAM and CPU/GPU; large models may not fit or may run slowly on consumer hardware
- Model licences vary by model and are separate from Ollama's MIT licence; check each model's terms before commercial use
- Cloud use sends prompts to Ollama's servers, needs an account/API key, and is billed per token beyond included credits; unused included credits do not roll over (official pricing FAQ, checked 2026-12-29)
- Compatibility is a subset: official docs note some Anthropic/OpenAI features (for example hosted web search and some tool controls) are not fully supported, and cloud structured outputs are unsupported

Full pricing and limits: [pricing-and-limits.md](pricing-and-limits.md).

## In this section

- [Capabilities](capabilities.md) — documented capabilities and how to delegate well
- [Channels and integrations](channels-and-integrations.md) — where it lives and what it connects to
- [Pricing and limits](pricing-and-limits.md) — published prices on 2026-12-29 and documented limits
- [Getting started](getting-started.md) — a safe first-week plan
- [Prompts](prompts.md) — original ready-to-copy prompts for Ollama
- [Templates](templates.md) — original delegation and review templates
- [Checklists](checklists.md) — original checklists before, during and after delegation
- [Safety and privacy](safety-and-privacy.md) — trust boundary, approvals and data hygiene
- [Sources](sources.md) — official links and sources checked

## Expanded reference library

Original, Ollama-specific material: 933 files in total — 10 overview pages, 66 category indexes and 857 library items. Illustrative examples and case studies are labelled as such; unconfirmed claims are marked NOT VERIFIED.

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

Measured counts: recount with `find agents/ollama -type f | wc -l` from the repository root.

## Official links

- [Official site](https://ollama.com)
- [GitHub repository](https://github.com/ollama/ollama)
- [Documentation](https://docs.ollama.com/cloud)
- [Tool calling docs](https://docs.ollama.com/capabilities/tool-calling)
