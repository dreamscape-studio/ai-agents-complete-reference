# AnythingLLM — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-28. Not affiliated with AnythingLLM or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## What it is

AnythingLLM organizes private AI work into workspaces, each with its own documents, conversations, prompts, and model settings. It can run downloaded local models through its built-in engine or connect to local runtimes and cloud providers chosen by the user. Documents are embedded into a vector database so answers can draw on retrieved passages and show sources. The same product family extends from a single-user desktop app to a multi-user Docker server and a managed private cloud instance.

| Field | Detail |
|---|---|
| Official name | AnythingLLM |
| Maker | Mintplex Labs |
| Type | A local-first, open-source AI workspace for document chat, retrieval-augmented generation, and agents across desktop, self-hosted, and managed-cloud deployments |
| GitHub repository | Mintplex-Labs/anything-llm measured on 2026-12-31: 69,816 stars, 7,981 forks, MIT License |
| Checked | 2026-12-28 |

## Documented capabilities at a glance

- Workspace-scoped document chat with retrieved context and source citations
- Ingestion of PDFs, text, office documents, web content, and other supported document types
- Built-in local LLM engine for compatible GGUF models on CPU or supported GPUs
- Connections to numerous local and cloud LLM providers, including Ollama, LM Studio, OpenAI, and Anthropic
- Configurable embedding models and vector databases, with LanceDB available by default
- Workspace agents for tasks such as web browsing, document work, and tool use
- No-code agent flows, custom agent skills, and Model Context Protocol server support in supported deployments
- Dynamic model routing, user or workspace memories, and cron-scheduled agent tasks
- Multi-user Docker deployment with permissions, custom roles, theming, and white-labeling
- Developer API and an embeddable website chat widget in the Docker deployment

Full list with workflow patterns: [capabilities.md](capabilities.md).

## Strengths

- MIT-licensed core allows inspection, self-hosting, modification, and commercial use under the licence terms
- Desktop use can begin locally without an account or separate vector-database service
- Provider flexibility avoids tying a workspace to one model vendor or runtime
- Desktop, Docker, mobile, and managed-cloud options cover individual through team use

## Honest limits

- Hosted Cloud has no built-in LLM and requires a connected local runtime or a cloud-provider API key
- Hosted Cloud does not support custom coded agents or MCP servers, according to the official limitations page
- Multi-user permissioning, custom roles, white-labeling, and the embeddable widget are Docker-version features rather than desktop features
- Local-model quality and speed depend heavily on available RAM, CPU, GPU, and model size; the default LanceDB path also has an AVX2 requirement on x86 systems
- Anonymous telemetry is present unless disabled, and prompts or documents sent to a selected cloud provider leave the local machine; the current Desktop Pro subscription price was NOT VERIFIED from an official pricing page

Full pricing and limits: [pricing-and-limits.md](pricing-and-limits.md).

## In this section

- [Capabilities](capabilities.md) — documented capabilities and how to delegate well
- [Channels and integrations](channels-and-integrations.md) — where it lives and what it connects to
- [Pricing and limits](pricing-and-limits.md) — published prices on 2026-12-28 and documented limits
- [Getting started](getting-started.md) — a safe first-week plan
- [Prompts](prompts.md) — original ready-to-copy prompts for AnythingLLM
- [Templates](templates.md) — original delegation and review templates
- [Checklists](checklists.md) — original checklists before, during and after delegation
- [Safety and privacy](safety-and-privacy.md) — trust boundary, approvals and data hygiene
- [Sources](sources.md) — official links and sources checked

## Expanded reference library

Original, AnythingLLM-specific material: 933 files in total — 10 overview pages, 66 category indexes and 857 library items. Illustrative examples and case studies are labelled as such; unconfirmed claims are marked NOT VERIFIED.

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

Measured counts: recount with `find agents/anythingllm -type f | wc -l` from the repository root.

## Official links

- [Official download](https://anythingllm.com/download)
- [Official documentation](https://docs.anythingllm.com/)
- [GitHub repository](https://github.com/Mintplex-Labs/anything-llm)
- [AnythingLLM Cloud documentation](https://docs.anythingllm.com/cloud/overview)
