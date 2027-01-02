# GPT4All — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-28. Not affiliated with GPT4All or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## What it is

GPT4All lets a user download quantized open-weight language models and chat with them on a Windows, macOS or Linux computer without a cloud account or API key. Its LocalDocs feature indexes selected local folders with on-device embeddings so answers can draw on private files while showing retrieved sources. Developers can also use the Python package or enable an OpenAI-compatible local HTTP server for other applications. As checked on 2026-12-28, the software remains downloadable and MIT-licensed, but development appears frozen after the February 2025 v3.10.0 release, so newer model architectures may not load.

| Field | Detail |
|---|---|
| Official name | GPT4All |
| Maker | Nomic AI |
| Type | Free MIT-licensed desktop app, Python SDK and local inference ecosystem for running open-weight LLMs on consumer hardware |
| GitHub repository | nomic-ai/gpt4all measured 2026-12-31 on GitHub: 77,332 stars, 8,236 forks, MIT License, not archived, 38 releases; latest release reported as v3.10.0 in February 2025 and last main-branch push reported 2025-05-27 |
| Checked | 2026-12-28 |

## Documented capabilities at a glance

- Offline desktop chat with downloaded GGUF models on Windows, Windows ARM, macOS and Ubuntu
- Built-in model browser for discovering and downloading supported open-weight models
- LocalDocs retrieval-augmented generation over local .txt, .pdf, .md and .rst collections
- On-device Nomic embedding models for LocalDocs indexing and semantic retrieval
- Source references shown for LocalDocs answers in chat
- OpenAI-compatible local API server, off by default, on localhost port 4891
- Python SDK installable with pip install gpt4all, with chat sessions and text generation
- CPU inference without a required GPU, with Auto, CPU, GPU and Apple Metal device options where supported
- Adjustable model and application settings including context, temperature, threads and download path
- Optional remote-provider and Nomic Embed API settings in later builds, separate from fully local use

Full list with workflow patterns: [capabilities.md](capabilities.md).

## Strengths

- Truly local by default: prompts, chats and LocalDocs indexes can stay on the user's machine with no subscription or per-token charge
- MIT licence permits commercial use of the software, while each downloaded model keeps its own upstream licence
- Approachable for non-developers through installers and a model gallery, yet scriptable through Python and a local HTTP API
- LocalDocs makes private document question-answering usable without setting up a separate vector database

## Honest limits

- Maintenance appears frozen: latest release v3.10.0 was in February 2025 and the main branch last pushed 2025-05-27; a reported non-maintained maintenance mode statement is NOT VERIFIED from a primary Nomic notice on the official download page
- Newer GGUF architectures released after its bundled backend may fail to load, and the curated model catalog can lag current releases
- Quality and speed are bounded by local hardware; larger models need substantial RAM or VRAM and CPU-only generation can be slow
- LocalDocs is snippet retrieval, not whole-document understanding: defaults retrieve few short excerpts and answers can still hallucinate
- Linux build is x86-64 only with no ARM build, macOS requires Monterey 12.6 or newer, and individual model licences vary despite the app being MIT

Full pricing and limits: [pricing-and-limits.md](pricing-and-limits.md).

## In this section

- [Capabilities](capabilities.md) — documented capabilities and how to delegate well
- [Channels and integrations](channels-and-integrations.md) — where it lives and what it connects to
- [Pricing and limits](pricing-and-limits.md) — published prices on 2026-12-28 and documented limits
- [Getting started](getting-started.md) — a safe first-week plan
- [Prompts](prompts.md) — original ready-to-copy prompts for GPT4All
- [Templates](templates.md) — original delegation and review templates
- [Checklists](checklists.md) — original checklists before, during and after delegation
- [Safety and privacy](safety-and-privacy.md) — trust boundary, approvals and data hygiene
- [Sources](sources.md) — official links and sources checked

## Expanded reference library

Original, GPT4All-specific material: 933 files in total — 10 overview pages, 66 category indexes and 857 library items. Illustrative examples and case studies are labelled as such; unconfirmed claims are marked NOT VERIFIED.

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

Measured counts: recount with `find agents/gpt4all -type f | wc -l` from the repository root.

## Official links

- [Official Site](https://www.nomic.ai/gpt4all)
- [Documentation](https://docs.gpt4all.io/)
- [GitHub Repository](https://github.com/nomic-ai/gpt4all)
- [Desktop Settings Documentation](https://docs.gpt4all.io/gpt4all_desktop/settings.html)
