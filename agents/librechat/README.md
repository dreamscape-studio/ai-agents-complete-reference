# LibreChat — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-29. Not affiliated with LibreChat or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## What it is

Open-source, self-hosted AI platform unifying cloud and local models with agents, MCP tools, memory, artifacts and multi-user access. Licence: MIT License (GitHub API licence: MIT, measured 2026-12-30). Platforms: Self-hosted web app (browser, incl. mobile web), Docker Compose, Kubernetes/Helm (NOT VERIFIED in this check), Linux server. Channels: Web chat UI, Agent channels incl. Slack (beta — NOT VERIFIED as stable), Agents API (NOT VERIFIED in this check), MCP servers, Custom Actions/APIs, Provider APIs: OpenAI, Anthropic, Google, Bedrock, Azure, local runtimes. Safety notes: Self-hosted data control; cloud providers receive prompts sent to them SSO/LDAP/2FA, roles and rate limiting for shared deployments Tool approval can gate MCP/Action calls; scope credentials least-privilege Operator owns patching, backups and sandbox isolation for code execution

| Field | Detail |
|---|---|
| Official name | LibreChat |
| Maker | LibreChat-AI project; acquired by ClickHouse in November 2025 and stated to remain MIT open source (checked 2026-12-29) |
| Type | Self-hosted AI assistant platform unifying cloud and local models with agents, MCP tools, memory and multi-user controls |
| GitHub repository | https://github.com/LibreChat-AI/LibreChat — 48,777 stars and 10,053 forks, measured 2026-12-31; licence: MIT License (GitHub API licence: MIT, measured 2026-12-31) |
| Checked | 2026-12-29 |

## Documented capabilities at a glance

- Unified chat workspace across OpenAI, Anthropic, Google, AWS Bedrock, Azure OpenAI, xAI, DeepSeek, Mistral, OpenRouter, Groq, Perplexity, Cohere and local runtimes such as Ollama, llama.cpp, vLLM and Apple MLX
- Agent Builder: saved agents with a chosen model, fixed instructions, files, tools, reusable skills, subagents/handoffs and tool-approval controls
- MCP server support and custom Actions turning web APIs into agent tools, with deferred tool discovery
- File search (RAG) with citations over uploaded documents, plus file context attached to agent instructions
- Web search with cited sources using a configured search provider and API keys
- Code interpreter / run-code capability in a self-hosted sandbox for calculations, data analysis and file/chart creation
- Artifacts: interactive apps, diagrams and documents rendered in a side panel from conversations
- Memory: agents can remember, update or forget details from chats where enabled by the administrator
- Projects, scheduled chats, agent channels (including Slack integration reported in beta) and GitHub/Linear event-driven agent work — beta status NOT VERIFIED for each
- Multimodal chat with voice and image generation where the connected provider/model supports it

Full list with workflow patterns: [capabilities.md](capabilities.md).

## Strengths

- Defensible personal-agent reference: a complete self-hosted assistant platform with first-class agents, skills, subagents and MCP, usable by one person or shared with a team
- Clean MIT licence: fork, rebrand and deploy internally or commercially without a branding clause, unlike Open WebUI
- Large adoption measured 2026-12-30: 48,749 GitHub stars and 10,049 forks for LibreChat-AI/LibreChat, pushed the same day; official site reports 48.7k stars
- Provider freedom in one interface: frontier cloud models and private local models side by side, switchable per conversation

## Honest limits

- No official hosted plan: installation, updates, backups, TLS and security are the operator's job, and the full stack needs MongoDB plus search/RAG services (Meilisearch, PostgreSQL/pgvector — NOT VERIFIED in this check)
- Model usage is billed separately by each provider; a free interface does not mean free inference unless local models are used
- Feature availability varies by provider and model: web search, memory, code execution, voice and image tools each need configuration, keys or a sandbox service
- Several newer capabilities (agent channels, scheduled/event-driven chats) were reported as beta — NOT VERIFIED as stable in this check
- Enterprise/support pricing is not transparently published — NOT VERIFIED; do not quote a per-seat price

Full pricing and limits: [pricing-and-limits.md](pricing-and-limits.md).

## In this section

- [Capabilities](capabilities.md) — documented capabilities and how to delegate well
- [Channels and integrations](channels-and-integrations.md) — where it lives and what it connects to
- [Pricing and limits](pricing-and-limits.md) — published prices on 2026-12-29 and documented limits
- [Getting started](getting-started.md) — a safe first-week plan
- [Prompts](prompts.md) — original ready-to-copy prompts for LibreChat
- [Templates](templates.md) — original delegation and review templates
- [Checklists](checklists.md) — original checklists before, during and after delegation
- [Safety and privacy](safety-and-privacy.md) — trust boundary, approvals and data hygiene
- [Sources](sources.md) — official links and sources checked

## Expanded reference library

Original, LibreChat-specific material: 933 files in total — 10 overview pages, 66 category indexes and 857 library items. Illustrative examples and case studies are labelled as such; unconfirmed claims are marked NOT VERIFIED.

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

Measured counts: recount with `find agents/librechat -type f | wc -l` from the repository root.

## Official links

- [Official site](https://librechat.ai/)
- [GitHub repository](https://github.com/LibreChat-AI/LibreChat)
- [Agents user guide](https://www.librechat.ai/docs/user_guides/agents)
- [Agents configuration reference](https://www.librechat.ai/docs/configuration/librechat_yaml/object_structure/agents)
