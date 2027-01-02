# PrivateGPT — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2027-01-01. Not affiliated with PrivateGPT or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## What it is

PrivateGPT is an open-source API layer, maintained by Zylon, that sits between your application and an OpenAI-compatible local inference server (such as Ollama, llama.cpp or vLLM) and adds the backend primitives private AI apps need: a messages API, file ingestion, retrieval with citations, built-in and custom tools, MCP connectors, skills, and structured database and CSV access. It does not run models itself and it is not a consumer assistant: its scope is deliberately narrow — private document question-answering and RAG-style applications on infrastructure you control, with a workbench UI for testing and demos. The code is Apache-2.0; Zylon sells the surrounding enterprise platform. Checked 2027-01-01; unconfirmed claims are marked NOT VERIFIED.

| Field | Detail |
|---|---|
| Official name | PrivateGPT |
| Maker | Zylon |
| Type | Open-source private AI API layer for local models: document ingestion, retrieval with citations (RAG), tools, MCP connectors and database/CSV access behind a Claude-style messages API — a developer backend, not a general-purpose assistant |
| GitHub repository | https://github.com/zylon-ai/private-gpt — 57,706 stars and 7,648 forks, measured 2027-01-01; licence: Apache-2.0; latest release v1.0.1 (2026-06-18) |
| Checked | 2027-01-01 |

## Documented capabilities at a glance

- Claude-style messages API with streaming, async operation and token counting
- File and artifact ingestion, including PDF and document parsing for retrieval
- Retrieval with citations and agentic RAG over your private documents
- Built-in tools mirroring the Claude API: web search, web fetch and code execution
- Custom tools and MCP connectors, including remote MCP servers
- Structured access to databases and CSV/tabular data, including text-to-SQL style querying
- Embeddings and orchestration against your own OpenAI-compatible inference server
- Skills support (basic, per the project's own compatibility table)
- Token-based API authentication for the local deployment
- Built-in workbench UI at /ui for testing ingestion, retrieval, tools and requests

Full list with workflow patterns: [capabilities.md](capabilities.md).

## Strengths

- Privacy by architecture: documents and inference stay on your infrastructure, with no cloud API dependency
- Citations make document answers auditable back to source passages
- A standard messages API means existing Claude-style client code can target local models
- It is the open core under Zylon's production enterprise platform, so the API is exercised in real deployments

## Honest limits

- Approval caution: approve it only for its narrow scope — private document Q&A/RAG backends; it is not a general assistant, has no consumer app, and the workbench UI is a demonstrator, not the product
- It runs no models itself: you must provision, size and maintain an inference server plus an embedding model, and answer quality is capped by the local models you can afford to run
- No OAuth or organisation management in the open layer (per the project's compatibility table); multi-user governance means building it yourself or buying Zylon
- Web search/fetch and code-execution tools can break the privacy boundary if enabled carelessly; each tool needs an explicit data-flow decision
- Enterprise features (RBAC, LDAP/AD, audit logs, air-gapped operation, support) belong to the commercial Zylon platform; open-core limits must be checked before committing

Full pricing and limits: [pricing-and-limits.md](pricing-and-limits.md).

## In this section

- [Capabilities](capabilities.md) — documented capabilities and how to delegate well
- [Channels and integrations](channels-and-integrations.md) — where it lives and what it connects to
- [Pricing and limits](pricing-and-limits.md) — published prices on 2027-01-01 and documented limits
- [Getting started](getting-started.md) — a safe first-week plan
- [Prompts](prompts.md) — original ready-to-copy prompts for PrivateGPT
- [Templates](templates.md) — original delegation and review templates
- [Checklists](checklists.md) — original checklists before, during and after delegation
- [Safety and privacy](safety-and-privacy.md) — trust boundary, approvals and data hygiene
- [Sources](sources.md) — official links and sources checked

## Expanded reference library

Original, PrivateGPT-specific material: 933 files in total — 10 overview pages, 66 category indexes and 857 library items. Illustrative examples and case studies are labelled as such; unconfirmed claims are marked NOT VERIFIED.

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

Measured counts: recount with `find agents/privategpt -type f | wc -l` from the repository root.

## Official links

- [Documentation](https://docs.privategpt.dev/)
- [GitHub repository](https://github.com/zylon-ai/private-gpt)
- [Latest release v1.0.1](https://github.com/zylon-ai/private-gpt/releases/tag/v1.0.1)
- [PrivateGPT by Zylon](https://www.zylon.ai/private-gpt)
