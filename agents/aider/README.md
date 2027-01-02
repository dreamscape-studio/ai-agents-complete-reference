# Aider — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-28. Not affiliated with Aider or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## What it is

Aider is a command-line coding assistant that works inside a project directory and applies model-generated edits directly to local files. It builds a repository map to give the model structural context beyond the files explicitly added to the chat, and it records changes as Git commits that can be inspected or reverted. Users choose the model, whether a hosted API model or a local one, and supply any required credentials themselves. The software is published under the Apache License 2.0, so there is no Aider subscription, although hosted model usage can still cost money.

| Field | Detail |
|---|---|
| Official name | Aider |
| Maker | Aider-AI (created by Paul Gauthier) |
| Type | Open-source terminal AI pair-programming tool that edits code in a local Git repository using a chosen LLM |
| GitHub repository | Aider-AI/aider on GitHub: 50,656 stars and 5,228 forks, Apache License 2.0, measured 2026-12-31 |
| Checked | 2026-12-28 |

## Documented capabilities at a glance

- Edit files in a local Git repository through a terminal chat session
- Build a repository map that supplies codebase structure as model context
- Connect to many hosted LLM providers, including Anthropic, OpenAI, Gemini, DeepSeek, and OpenRouter
- Use local models through routes such as Ollama and LM Studio
- Automatically commit accepted changes to Git with generated commit messages
- Run configured linters and tests after edits and attempt fixes from their output
- Work across more than 100 programming and markup languages
- Use code, architect, ask, and help chat modes for different kinds of interaction
- Add images and web pages to a chat as visual or reference context
- Watch for AI comments in an editor, accept voice requests, and support scripted command-line or Python use

Full list with workflow patterns: [capabilities.md](capabilities.md).

## Strengths

- Model choice is unusually open, including local models and bring-your-own API keys
- Git-native workflow makes each AI change reviewable, diffable, and reversible
- Repository mapping helps the model orient itself in larger existing codebases
- Apache-2.0 licensing permits use, modification, and redistribution with licence conditions

## Honest limits

- A capable model is still required: hosted APIs need an account and key, while local models need suitable hardware and context settings
- Hosted-model token costs vary with repository context, added files, chat history, and model choice, so monthly spend is not fixed
- Edit quality depends heavily on the selected model and can produce incorrect or incomplete changes that require review and testing
- The primary experience is terminal- and Git-centred rather than a full graphical IDE, despite editor-watching and browser options
- Official homepage model examples checked on 2026-12-28 still highlighted older model generations, so built-in aliases and examples may lag the newest releases; the pace of future releases is NOT VERIFIED

Full pricing and limits: [pricing-and-limits.md](pricing-and-limits.md).

## In this section

- [Capabilities](capabilities.md) — documented capabilities and how to delegate well
- [Channels and integrations](channels-and-integrations.md) — where it lives and what it connects to
- [Pricing and limits](pricing-and-limits.md) — published prices on 2026-12-28 and documented limits
- [Getting started](getting-started.md) — a safe first-week plan
- [Prompts](prompts.md) — original ready-to-copy prompts for Aider
- [Templates](templates.md) — original delegation and review templates
- [Checklists](checklists.md) — original checklists before, during and after delegation
- [Safety and privacy](safety-and-privacy.md) — trust boundary, approvals and data hygiene
- [Sources](sources.md) — official links and sources checked

## Expanded reference library

Original, Aider-specific material: 933 files in total — 10 overview pages, 66 category indexes and 857 library items. Illustrative examples and case studies are labelled as such; unconfirmed claims are marked NOT VERIFIED.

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

Measured counts: recount with `find agents/aider -type f | wc -l` from the repository root.

## Official links

- [Official Website](https://aider.chat/)
- [Documentation](https://aider.chat/docs/)
- [Installation Guide](https://aider.chat/docs/install.html)
- [GitHub Repository](https://github.com/Aider-AI/aider)
