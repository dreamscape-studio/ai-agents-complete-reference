# SillyTavern — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-30. Not affiliated with SillyTavern or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## What it is

SillyTavern is the leading local frontend for character, persona and story chat: character cards, lorebooks, group chats, voice and image extensions, and precise prompt control over whatever model backend you connect. Licence: GNU Affero General Public License v3.0 for SillyTavern itself (some bundled parts under their own licences); this reference is original text and copies no SillyTavern code or documentation. Checked 2026-12-30; unconfirmed claims are marked NOT VERIFIED.

| Field | Detail |
|---|---|
| Official name | SillyTavern |
| Maker | SillyTavern community |
| Type | Locally installed LLM frontend for power users: character and persona chat, lorebooks, group chats and deep prompt control over any local or cloud model |
| GitHub repository | https://github.com/SillyTavern/SillyTavern — 37,277 stars and 6,957 forks, measured 2026-12-31; licence: AGPL-3.0 (TavernAI 1.2.8 portions MIT; bundled fonts, icons and libraries under their own licences) |
| Checked | 2026-12-30 |

## Documented capabilities at a glance

- Unified interface for many LLM backends: KoboldAI/CPP, Horde, NovelAI, text-generation-webui, Tabby, OpenAI, OpenRouter, Claude, Mistral and more
- Character cards and personas with multi-character group chats and a Visual Novel Mode
- WorldInfo lorebooks that inject setting facts only when keywords trigger them
- Deep prompt control: presets, regex scripts, quick replies and auto-translate
- Image generation through Automatic1111/ComfyUI APIs inside the chat
- Text-to-speech voice models for spoken character replies
- Third-party extensions ecosystem for extra features
- Local web app (Node.js 20+) with mobile-friendly layout, Docker and Android via Termux
- Chats, characters and settings stored locally; no hosted service and no programmatic tracking
- Free with a local backend, or pay only your cloud API bill

Full list with workflow patterns: [capabilities.md](capabilities.md).

## Strengths

- Deepest character/persona toolkit in its class: cards, lorebooks, group dynamics and prompt surgery in one place
- Backend-agnostic: swap local and cloud models without losing characters or chats
- Private by architecture: local install, local storage, inference privacy decided by the backend you choose
- Large extension and character-card community to learn from

## Honest limits

- Frontend only: it ships no model, so you must connect a backend or API key before anything answers
- Steep learning curve by design; not a ready-to-chat general assistant
- No built-in multi-user account system like Open WebUI; a personal power tool
- AGPL-3.0 copyleft applies to redistribution or hosted modifications of SillyTavern itself
- Imported presets, character cards and extensions can carry scripts: install only from trusted sources

Full pricing and limits: [pricing-and-limits.md](pricing-and-limits.md).

## In this section

- [Capabilities](capabilities.md) — documented capabilities and how to delegate well
- [Channels and integrations](channels-and-integrations.md) — where it lives and what it connects to
- [Pricing and limits](pricing-and-limits.md) — published prices on 2026-12-30 and documented limits
- [Getting started](getting-started.md) — a safe first-week plan
- [Prompts](prompts.md) — original ready-to-copy prompts for SillyTavern
- [Templates](templates.md) — original delegation and review templates
- [Checklists](checklists.md) — original checklists before, during and after delegation
- [Safety and privacy](safety-and-privacy.md) — trust boundary, approvals and data hygiene
- [Sources](sources.md) — official links and sources checked

## Expanded reference library

Original, SillyTavern-specific material: 933 files in total — 10 overview pages, 66 category indexes and 857 library items. Illustrative examples and case studies are labelled as such; unconfirmed claims are marked NOT VERIFIED.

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

Measured counts: recount with `find agents/sillytavern -type f | wc -l` from the repository root.

## Official links

- [Documentation](https://docs.sillytavern.app)
- [GitHub repository](https://github.com/SillyTavern/SillyTavern)
- [Install guides](https://docs.sillytavern.app)
- [Licence](https://github.com/SillyTavern/SillyTavern/blob/release/LICENSE)
