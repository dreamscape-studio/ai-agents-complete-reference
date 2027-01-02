# Leon — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-27. Not affiliated with Leon or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## What it is

Leon is an open-source personal assistant you run yourself: a continuous agent loop acts, observes tool results, checks outcomes and recovers from failures, with profile-isolated memory and native plus agent skills. Leon Desktop 2.0 is pre-alpha for macOS, Windows and Linux; the previous version runs from source with a local web app.

| Field | Detail |
|---|---|
| Official name | Leon |
| Maker | Louis Grenard (@grenlouis), started 2017, first open-source release 2019 |
| Type | Open-source, self-hosted personal AI assistant with its own agent loop (MIT) |
| GitHub repository | Official repository leon-ai/leon: 17,802 stars, 1,510 forks, measured 2026-12-31 via GitHub API |
| Checked | 2026-12-27 |

## Documented capabilities at a glance

- Continuous agent loop that acts, observes tool results, checks outcomes and recovers from failures
- Tool execution in isolated workers, including concurrent independent calls
- Progressive context management: relevant tool guidance loaded per task, large outputs kept in artifacts, older exchanges compacted
- Multi-layer, profile-isolated memory: temporary context, persistent facts and preferences, daily summaries, recent discussion
- Native skills with explicit actions and agent skills for flexible tasks, one tool system
- Local or remote models; the owner chooses connected models and services
- Desktop downloads for macOS (Apple silicon), Windows x64 and Linux x64/ARM64; source install with Node.js 24+ and pnpm
- Aurora component library for interactive charts, forms and visual answers
- Vibes ambient scenes following season, time of day and weather
- In-development introspection/diary and pulse mechanisms for reflection and proactive pending-task review (official Road to 2.0 post)

Full list with workflow patterns: [capabilities.md](capabilities.md).

## Strengths

- Free and open source under MIT; your data and models stay under your control
- Real agent loop with tool execution, recovery and memory, not only chat
- Local or remote models, chosen by the owner
- Active development toward 2.0 with a public roadmap

## Honest limits

- Leon Desktop 2.0 is explicitly pre-alpha; interfaces and behaviour may change
- New 2.0 documentation is still being written; older guides mostly describe the previous version
- The Windows installer is currently unsigned and may trigger warnings
- Running from source needs technical setup: Node.js 24+, pnpm and local troubleshooting
- Remote-model API and hosting costs are the owner's; project benchmark claims are selected-task comparisons, not independent proof

Full pricing and limits: [pricing-and-limits.md](pricing-and-limits.md).

## In this section

- [Capabilities](capabilities.md) — documented capabilities and how to delegate well
- [Channels and integrations](channels-and-integrations.md) — where it lives and what it connects to
- [Pricing and limits](pricing-and-limits.md) — published prices on 2026-12-27 and documented limits
- [Getting started](getting-started.md) — a safe first-week plan
- [Prompts](prompts.md) — original ready-to-copy prompts for Leon
- [Templates](templates.md) — original delegation and review templates
- [Checklists](checklists.md) — original checklists before, during and after delegation
- [Safety and privacy](safety-and-privacy.md) — trust boundary, approvals and data hygiene
- [Sources](sources.md) — official links and sources checked

## Expanded reference library

Original, Leon-specific material: 933 files in total — 10 overview pages, 66 category indexes and 857 library items. Illustrative examples and case studies are labelled as such; unconfirmed claims are marked NOT VERIFIED.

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

Measured counts: recount with `find agents/leon -type f | wc -l` from the repository root.

## Official links

- [Leon](https://getleon.ai)
- [Leon on GitHub](https://github.com/leon-ai/leon)
- [Road to 2.0](https://blog.getleon.ai/road-to-2-0/)
- [The story behind Leon](https://blog.getleon.ai/the-story-behind-leon/)
