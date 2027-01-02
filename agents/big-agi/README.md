# Big-AGI — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2027-01-01. Not affiliated with Big-AGI or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## What it is

Big-AGI is an open-source, local-first multi-model workspace built for expert use: you bring your own API keys (or local model servers such as Ollama and LocalAI), switch models mid-conversation, tune generation parameters, and run Beam to compare several models side by side and merge their answers. It can be self-hosted with Docker or Vercel, or used hosted at big-agi.com on free and Pro tiers. The open code is MIT-licensed; model usage itself is billed by whichever providers you connect, so a free app does not mean free inference. Checked 2027-01-01; unconfirmed claims are marked NOT VERIFIED.

| Field | Detail |
|---|---|
| Official name | Big-AGI |
| Maker | Big-AGI (enricoros) |
| Type | Open-source multi-model AI workspace for experts: switch models mid-chat with your own API keys or local servers, compare models side by side in Beam, and self-host or use the hosted free/Pro tiers |
| GitHub repository | https://github.com/enricoros/big-AGI — 7,193 stars and 1,614 forks, measured 2027-01-01; licence: MIT; latest release v2.2.0 (2026-12-23). Vendor model counts vary between the repo description and README, so the exact supported-model count is NOT VERIFIED here |
| Checked | 2027-01-01 |

## Documented capabilities at a glance

- Multi-model chat: switch providers and models mid-conversation without losing context
- Beam: run several models in parallel on one prompt, compare answers, and merge them
- Bring-your-own-keys for 20+ hosted providers, plus any OpenAI-compatible endpoint
- Local model servers: Ollama, LocalAI and LM Studio alongside cloud models
- Personas: reusable system-prompt roles, including a persona creator
- AI Inspector: inspect requests and responses for debugging and cost awareness
- Image generation and editing, attachments, diagrams and multi-modal input (model-dependent)
- Web search with citations for supported models, plus voice modes (provider-dependent)
- Local-first storage, chat search, export/import, and folders for organising work
- Self-host with Docker or Vercel, or use hosted big-agi.com with optional Pro sync

Full list with workflow patterns: [capabilities.md](capabilities.md).

## Strengths

- Beam turns model disagreement into a visible signal instead of a single unverifiable answer
- No vendor lock-in: your keys, your providers, local models and cloud models in one surface
- Local-first design and self-hosting keep chat data under your control by default
- Actively released: v2.2.0 shipped 2026-12-23, with frequent model-support updates

## Honest limits

- Approval caution: before self-hosting for a team, update to v2.2.0 or later and rotate any server-side vendor keys used on versions before 2.1.2, per the project's own security advisory GHSA-ch4v-7g48-395f
- Free software, paid inference: every hosted model call is billed to your own provider keys, and Beam multiplies that cost by the number of models compared
- Self-hosting means you own updates, backups, access control and key storage; there is no managed safety net on the open tier
- Hosted sync and storage are Pro features; the free hosted tier is local to one browser/device (exact free-tier limits NOT VERIFIED)
- Feature depth varies sharply by provider and model; search, voice, image and reasoning support must be checked per model, not assumed

Full pricing and limits: [pricing-and-limits.md](pricing-and-limits.md).

## In this section

- [Capabilities](capabilities.md) — documented capabilities and how to delegate well
- [Channels and integrations](channels-and-integrations.md) — where it lives and what it connects to
- [Pricing and limits](pricing-and-limits.md) — published prices on 2027-01-01 and documented limits
- [Getting started](getting-started.md) — a safe first-week plan
- [Prompts](prompts.md) — original ready-to-copy prompts for Big-AGI
- [Templates](templates.md) — original delegation and review templates
- [Checklists](checklists.md) — original checklists before, during and after delegation
- [Safety and privacy](safety-and-privacy.md) — trust boundary, approvals and data hygiene
- [Sources](sources.md) — official links and sources checked

## Expanded reference library

Original, Big-AGI-specific material: 933 files in total — 10 overview pages, 66 category indexes and 857 library items. Illustrative examples and case studies are labelled as such; unconfirmed claims are marked NOT VERIFIED.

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

Measured counts: recount with `find agents/big-agi -type f | wc -l` from the repository root.

## Official links

- [Official site](https://big-agi.com)
- [GitHub repository](https://github.com/enricoros/big-AGI)
- [Latest release v2.2.0](https://github.com/enricoros/big-AGI/releases/tag/v2.2.0)
- [Beam feature page](https://big-agi.com/beam)
