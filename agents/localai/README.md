# LocalAI — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-30. Not affiliated with LocalAI or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## What it is

LocalAI runs text, vision, speech, image and more on your own machines and wraps it in saved agents, chats, knowledge collections and add-ons — a self-hosted assistant platform rather than a single model runner. Licence: MIT for the LocalAI code; every model and backend keeps its own licence, so check each model before commercial use. Checked 2026-12-30; unconfirmed claims are marked NOT VERIFIED.

| Field | Detail |
|---|---|
| Official name | LocalAI |
| Maker | LocalAI community (mudler) |
| Type | Self-hosted open-source AI engine and personal/team assistant with saved agents, chats, files and multimodal models on your own hardware behind OpenAI/Anthropic-compatible APIs |
| GitHub repository | https://github.com/mudler/LocalAI — 51,246 stars and 4,761 forks, measured 2026-12-31; licence: MIT for the LocalAI code, model weights and backends under their own licences |
| Checked | 2026-12-30 |

## Documented capabilities at a glance

- Saved agents with tools, skills, files, Knowledge collections, Projects and triggers in the web UI
- 80+ backends: text, vision, speech-to-text, text-to-speech and realtime speech, image, video, music, embeddings, reranking and object detection
- OpenAI- and Anthropic-compatible API formats, so existing clients and agents can point at your own server
- MCP client and server support for tool integration in both directions
- Add-ons library: office documents, sandbox, tables, chat apps, mail and calendar
- Terminal agent that asks approval before state-changing actions
- Models from the built-in gallery, Hugging Face, the Ollama OCI registry and other OCI registries
- Runs on CPU or GPU across NVIDIA, AMD, Intel, Apple Silicon, Vulkan and Jetson hardware
- Docker, Docker Compose, Kubernetes/Helm, Podman and desktop app (macOS/Linux; Windows experimental)
- API-key authentication with roles and quotas, plus a distributed/P2P mode

Full list with workflow patterns: [capabilities.md](capabilities.md).

## Strengths

- One self-hosted surface for models, agents, knowledge and add-ons instead of stitching five tools together
- API compatibility means your data stays home while the client ecosystem stays open
- Multimodal breadth (speech, image, video, embeddings) on hardware you already own
- MIT-licensed code with an active community and model gallery

## Honest limits

- More an engine and platform than a turnkey consumer assistant: setup and model choice are on you
- Model licences vary and some bar commercial use; the MIT code licence does not cover weights
- Windows desktop is experimental, and team roles/quotas were in development builds per the README
- Heavy models still need suitable RAM or GPU despite CPU support
- Operator must enable authentication before exposing the service; a built-in agent that can read files and run commands must be treated as potentially destructive

Full pricing and limits: [pricing-and-limits.md](pricing-and-limits.md).

## In this section

- [Capabilities](capabilities.md) — documented capabilities and how to delegate well
- [Channels and integrations](channels-and-integrations.md) — where it lives and what it connects to
- [Pricing and limits](pricing-and-limits.md) — published prices on 2026-12-30 and documented limits
- [Getting started](getting-started.md) — a safe first-week plan
- [Prompts](prompts.md) — original ready-to-copy prompts for LocalAI
- [Templates](templates.md) — original delegation and review templates
- [Checklists](checklists.md) — original checklists before, during and after delegation
- [Safety and privacy](safety-and-privacy.md) — trust boundary, approvals and data hygiene
- [Sources](sources.md) — official links and sources checked

## Expanded reference library

Original, LocalAI-specific material: 933 files in total — 10 overview pages, 66 category indexes and 857 library items. Illustrative examples and case studies are labelled as such; unconfirmed claims are marked NOT VERIFIED.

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

Measured counts: recount with `find agents/localai -type f | wc -l` from the repository root.

## Official links

- [Official site](https://localai.io/)
- [GitHub repository](https://github.com/mudler/LocalAI)
- [Documentation and model gallery](https://localai.io/)
