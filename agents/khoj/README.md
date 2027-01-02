# Khoj — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-26. Not affiliated with Khoj or
> its maker. Where this page and official sources conflict, the official
> source wins. Items marked NOT VERIFIED could not be confirmed from
> official/public sources on the check date.

## What it is

Khoj is a self-hosted personal AI app: point it at your Markdown, org-mode, PDFs, Word documents, Notion or a GitHub repository and it indexes them for semantic search, then answers in chat with references, mixing in web results when your notes run out. It can use online or local LLMs, build custom agents, schedule automations and do deep research. The hosted Khoj Cloud has shut down, so Khoj is self-hosted only, and the project states it is in maintenance mode, with Pipali as the team's actively developed local AI coworker. This reference is original text only; no upstream code or documentation is copied.

| Field | Detail |
|---|---|
| Official name | Khoj |
| Maker | Khoj Inc. and open-source contributors |
| Type | Self-hosted open-source personal AI second brain over your documents and the web, with custom agents and scheduled automations |
| GitHub repository | khoj-ai/khoj (AGPL-3.0): 38,569 stars, 2,612 forks, measured 2026-12-30 via GitHub API |
| Checked | 2026-12-26 |

## Documented capabilities at a glance

- Semantic search and cited answers over your own documents (Markdown, org-mode, PDF, Word, Notion, GitHub)
- Web search answers mixed with private document retrieval
- Any online or local LLM: GPT, Claude, Gemini, DeepSeek, Kimi or local models such as via Ollama
- Custom agents with their own prompts and tools
- Scheduled automations and deep research runs
- Clients for browser, Obsidian, Emacs, desktop and phone; WhatsApp client reported (current status NOT VERIFIED)
- Code execution, image generation and voice features documented in the project
- Self-hosting with Docker Compose or pip install khoj
- Scales from on-device personal use to multi-user deployment

Full list with workflow patterns: [capabilities.md](capabilities.md).

## Strengths

- Your documents stay on infrastructure you control; no hosted cloud required
- Model freedom: swap cloud and local LLMs without changing your knowledge base
- Cited answers over private notes plus the web in one chat
- Open source under AGPL-3.0 with a large public repository

## Honest limits

- Maintenance mode: only bug fixes and targeted high-value features; successor project is Pipali
- Khoj Cloud is shut down; self-hosting means you run, secure, back up and upgrade the server
- AGPL-3.0 copyleft: network-facing modified deployments must offer source; unsuitable for closed embedding without advice
- Telemetry on by default reported by third-party scans; check and disable if unwanted (NOT VERIFIED in current release)
- Answer quality depends on your indexing, chunking and chosen model

Full pricing and limits: [pricing-and-limits.md](pricing-and-limits.md).

## In this section

- [Capabilities](capabilities.md) — documented capabilities and how to delegate well
- [Channels and integrations](channels-and-integrations.md) — where it lives and what it connects to
- [Pricing and limits](pricing-and-limits.md) — published prices on 2026-12-26 and documented limits
- [Getting started](getting-started.md) — a safe first-week plan
- [Prompts](prompts.md) — original ready-to-copy prompts for Khoj
- [Templates](templates.md) — original delegation and review templates
- [Checklists](checklists.md) — original checklists before, during and after delegation
- [Safety and privacy](safety-and-privacy.md) — trust boundary, approvals and data hygiene
- [Sources](sources.md) — official links and sources checked

## Expanded reference library

Original, Khoj-specific material: 933 files in total — 10 overview pages, 66 category indexes and 857 library items. Illustrative examples and case
studies are labelled as such; unconfirmed claims are marked NOT VERIFIED.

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

Measured counts: recount with `find agents/khoj -type f | wc -l` from the
repository root.

## Official links

- [Khoj on GitHub](https://github.com/khoj-ai/khoj)
- [Khoj docs](https://docs.khoj.dev)
- [Khoj](https://khoj.dev)
