# Letta — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-30. Not affiliated with Letta or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## What it is

Letta builds stateful agents that keep identity and memory across conversations, learn from use, run on schedules and reach you on messaging channels — as a hosted service or a fully local runtime with no account. Licence: Apache License 2.0 for the Letta Code harness; hosted cloud terms are separate. Checked 2026-12-30; unconfirmed claims are marked NOT VERIFIED.

| Field | Detail |
|---|---|
| Official name | Letta |
| Maker | Letta (formerly MemGPT) |
| Type | Stateful, self-improving personal-agent harness with persistent memory and identity, proactive schedules and messaging channels, hosted or fully local/self-hosted |
| GitHub repository | https://github.com/letta-ai/letta-code — 4,111 stars, measured 2026-12-31; licence: Apache License 2.0 for the Letta Code harness. The legacy letta-ai/letta V1 server is retired; its star count is not used here (NOT VERIFIED today) |
| Checked | 2026-12-30 |

## Documented capabilities at a glance

- Git-versioned memory filesystem (MemFS) with memory blocks and background dreaming/reflection that consolidates what the agent learned
- Persistent identity across conversations: one agent, many conversations, shared memory and message search
- Skills the agent can create or import, system-prompt learning, and mods that extend the harness
- Subagents for delegated work, plus schedules, crons and heartbeats for proactive runs
- Messaging channels: Telegram, WhatsApp, Slack, Discord and Signal, plus custom channels on the local backend
- Model switching across API providers, coding plans, gateways and local inference (Ollama, LM Studio, llama.cpp, OpenAI-compatible endpoints)
- CLI install via npm (@letta-ai/letta-code, Node.js 22.19+) or uv/pipx, plus web, desktop and mobile access via chat.letta.com
- Headless and CI mode for unattended runs with the same memory
- Remote computers and cloud sandboxes for heavier work, billed per running hour
- TypeScript Agent SDK to embed stateful agents in your own applications

Full list with workflow patterns: [capabilities.md](capabilities.md).

## Strengths

- Memory-first by design: identity and facts persist and are versioned, so corrections can be inspected and rolled back
- Runs fully local with no account, or hosted when you want channels and sandboxes without operating anything
- Proactive surface (schedules, heartbeats, messaging channels) matches a real personal assistant, not just a chat window
- Open Apache-2.0 harness: the agent loop is inspectable instead of a black box

## Honest limits

- Developer-first surface: no no-code builder, and the connector catalog is narrow (messaging plus GitHub mainly)
- Fast-moving product: MemGPT/V1-era tutorials are stale and AgentFile export/import was removed
- Free tier includes no model usage: bring your own API keys or buy credits
- Heavy use costs well beyond the Pro credit: vendor estimates put power users around $200+/month in usage
- Automatic client-side dreaming is disabled by default on native Windows

Full pricing and limits: [pricing-and-limits.md](pricing-and-limits.md).

## In this section

- [Capabilities](capabilities.md) — documented capabilities and how to delegate well
- [Channels and integrations](channels-and-integrations.md) — where it lives and what it connects to
- [Pricing and limits](pricing-and-limits.md) — published prices on 2026-12-30 and documented limits
- [Getting started](getting-started.md) — a safe first-week plan
- [Prompts](prompts.md) — original ready-to-copy prompts for Letta
- [Templates](templates.md) — original delegation and review templates
- [Checklists](checklists.md) — original checklists before, during and after delegation
- [Safety and privacy](safety-and-privacy.md) — trust boundary, approvals and data hygiene
- [Sources](sources.md) — official links and sources checked

## Expanded reference library

Original, Letta-specific material: 933 files in total — 10 overview pages, 66 category indexes and 857 library items. Illustrative examples and case studies are labelled as such; unconfirmed claims are marked NOT VERIFIED.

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

Measured counts: recount with `find agents/letta -type f | wc -l` from the repository root.

## Official links

- [Official site](https://www.letta.com/)
- [GitHub repository](https://github.com/letta-ai/letta-code)
- [Documentation](https://docs.letta.com/llms.txt)
- [Pricing](https://docs.letta.com/pricing/index.md) — checked 2027-01-01: this URL now resolves to the Letta Code Quickstart with no pricing; current official pricing NOT VERIFIED, snapshot kept
