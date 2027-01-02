# Open WebUI — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-29. Not affiliated with Open WebUI or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## What it is

Self-hosted AI platform and chat interface for local and cloud models, with knowledge bases, tools, voice and multi-user access control. Licence: Open WebUI License: BSD-3-Clause plus a branding clause (source-available, not OSI-approved open source; GitHub API licence NOASSERTION, measured 2026-12-30). Code up to v0.6.5 remains BSD-3-Clause. Platforms: Self-hosted web app (browser), Docker, pip/Python package, Linux server, Offline/air-gapped deployment. This reference is original text only; no upstream code or documentation is copied. Channels: Web chat UI, Notes, Channels, Voice/video calls, API connections to Ollama/OpenAI/Anthropic/OpenAI-compatible providers, MCP and OpenAPI tool servers. Safety notes: Self-hosting keeps data on chosen infrastructure; cloud providers receive prompts sent to them RBAC/SSO/LDAP/SCIM control who can use models, knowledge and features Extensions/functions execute code: vet before installing Operator owns patching, backups, TLS and network exposure

| Field | Detail |
|---|---|
| Official name | Open WebUI |
| Maker | Open WebUI Inc. (project created by Timothy Jaeryang Baek) |
| Type | Self-hosted AI assistant platform and chat interface for local and cloud models, with knowledge bases, tools and multi-user controls |
| GitHub repository | https://github.com/open-webui/open-webui — 162,555 stars and 23,537 forks, measured 2026-12-31; licence: Open WebUI License: BSD-3-Clause plus a branding clause (source-available, not OSI-approved open source; GitHub API licence NOASSERTION, measured 2026-12-31). Code up to v0.6.5 remains BSD-3-Clause |
| Checked | 2026-12-29 |

## Documented capabilities at a glance

- Self-hosted web chat interface connecting Ollama, OpenAI, Anthropic and any OpenAI-compatible endpoint in one workspace
- Knowledge bases and RAG over uploaded documents with hybrid BM25 plus vector search, reranking and a choice of vector databases (vector database count version-dependent — NOT VERIFIED)
- Web search with citations during conversations, using configured search providers
- Built-in tools the model can call, MCP servers, OpenAPI tool servers, sub-agents, timers and automations for delegated and scheduled work
- Custom models, system prompts, parameters, router models, and Python functions (pipes, filters, actions) to extend behaviour
- Voice input and output, voice/video calls, vision, image generation/editing and video generation with configured providers
- Notes, Channels and shared collaboration spaces alongside chat, with conversation history, organisation and search
- Multi-user administration: roles, groups, granular RBAC permissions, SSO/OIDC, SAML, LDAP and SCIM provisioning in the free edition
- Open Terminal: a sandboxed computer per person/chat/model on your own servers for commands, files and coding agents (enterprise Terminals offering; exact edition split NOT VERIFIED)
- Analytics and model evaluation, audit logs and instance settings for administrators

Full list with workflow patterns: [capabilities.md](capabilities.md).

## Strengths

- Defensible personal-agent reference: a complete self-hosted assistant surface (chat, knowledge, tools, voice, automations) for one person or a household/team, comparable to AnythingLLM and LibreChat-class entries
- Free at any user count with branding intact, including SSO, RBAC, LDAP and SCIM that many rivals gate behind paid tiers
- Very large adoption measured 2026-12-30: 162,490 GitHub stars and 23,524 forks for open-webui/open-webui, pushed the same day
- Data residency control: self-hosting keeps conversations and documents on infrastructure you choose, including fully offline local-model setups

## Honest limits

- Not OSI open source since v0.6.6: the branding clause restricts rebranding above 50 users without an enterprise licence; do not describe it as plain BSD-3 or MIT
- Enterprise pricing is not published (custom quote) — NOT VERIFIED; budget holders must contact the vendor
- It is a large web application you must patch, back up and secure yourself; frequent releases and security advisories mean upgrade discipline is required
- Quality depends entirely on connected models and providers; cloud API keys mean prompts leave your server and per-token bills apply
- Advanced features (web search, voice, image/video, terminals) need extra providers, containers or configuration and may not work in a minimal install

Full pricing and limits: [pricing-and-limits.md](pricing-and-limits.md).

## In this section

- [Capabilities](capabilities.md) — documented capabilities and how to delegate well
- [Channels and integrations](channels-and-integrations.md) — where it lives and what it connects to
- [Pricing and limits](pricing-and-limits.md) — published prices on 2026-12-29 and documented limits
- [Getting started](getting-started.md) — a safe first-week plan
- [Prompts](prompts.md) — original ready-to-copy prompts for Open WebUI
- [Templates](templates.md) — original delegation and review templates
- [Checklists](checklists.md) — original checklists before, during and after delegation
- [Safety and privacy](safety-and-privacy.md) — trust boundary, approvals and data hygiene
- [Sources](sources.md) — official links and sources checked

## Expanded reference library

Original, Open WebUI-specific material: 933 files in total — 10 overview pages, 66 category indexes and 857 library items. Illustrative examples and case studies are labelled as such; unconfirmed claims are marked NOT VERIFIED.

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

Measured counts: recount with `find agents/open-webui -type f | wc -l` from the repository root.

## Official links

- [Official site](https://openwebui.com)
- [GitHub repository](https://github.com/open-webui/open-webui)
- [Documentation features](https://docs.openwebui.com/features.txt)
- [Permissions and RBAC docs](https://docs.openwebui.com/features/authentication-access/rbac/permissions.txt)
