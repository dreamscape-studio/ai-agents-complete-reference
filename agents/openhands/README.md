# OpenHands — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2027-01-02. Not affiliated with OpenHands or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## What it is

OpenHands is an open-source platform for running AI coding agents on real engineering work: the agent edits code, runs commands and tests in a sandboxed workspace, and can open pull requests from issues. It began in March 2024 as OpenDevin and is made by All Hands AI. The open-source Agent Canvas workspace and the Software Agent SDK are MIT-licensed and self-hostable with your own model keys; OpenHands Cloud is a free hosted single-user option, and Teams/Enterprise add self-hosted multi-user governance. Checked 2027-01-02; unconfirmed claims are marked NOT VERIFIED.

| Field | Detail |
|---|---|
| Official name | OpenHands |
| Maker | All Hands AI |
| Type | Open-source platform for AI coding agents: run an autonomous software-development agent in a sandboxed workspace locally, self-hosted, or in OpenHands Cloud, with your own model keys |
| GitHub repository | https://github.com/OpenHands/OpenHands — 96,844 stars and 13,068 forks measured 2027-01-02; licence: MIT (main repository and SDK; check each repository's own licence); latest release v1.60.1 (2027-01-01) |
| Checked | 2027-01-02 |

## Documented capabilities at a glance

- Autonomous coding agent: edits files, runs shell commands and tests inside a sandboxed workspace
- Issue-to-pull-request flow: label an issue and review the resulting pull request
- Agent Canvas: self-hosted workspace to start conversations and manage automations
- Bring your own model: hosted providers or local models through LiteLLM-compatible routes
- OpenHands Cloud: hosted sandboxes with GitHub, GitLab, Bitbucket and Slack integrations
- Software Agent SDK: build and embed your own agents on the same engine (MIT)
- Scheduled and event-driven automations for recurring engineering tasks
- Microagents and repository instructions to steer behaviour per project
- Teams/Enterprise: roles, SSO, budgets and service accounts on your infrastructure
- REST API and webhooks for integrating agent runs into your own tooling

Full list with workflow patterns: [capabilities.md](capabilities.md).

## Strengths

- Sandboxed execution keeps agent shell access off your own machine by default
- MIT open core with self-hosting avoids vendor lock-in for the agent itself
- Issue-to-PR workflow fits existing Git review habits instead of replacing them
- Actively released: v1.57.0 shipped 2026-12-18 with frequent updates

## Honest limits

- Approval caution: the agent runs code and shell commands in its sandbox — review diffs and test results before merging, and never give it production credentials
- Free software, paid inference: model calls are billed to your own provider keys, and long autonomous runs can consume large token budgets
- Self-hosting means you own updates, backups, sandbox isolation and key storage; the open tier has no managed safety net
- Licence scope: MIT covers the main repository and SDK; enterprise components carry separate terms — check each repository before redistributing
- Cloud conversation limits and exact session caps are NOT VERIFIED here; confirm on the official pricing page before relying on them

Full pricing and limits: [pricing-and-limits.md](pricing-and-limits.md).

## In this section

- [Capabilities](capabilities.md) — documented capabilities and how to delegate well
- [Channels and integrations](channels-and-integrations.md) — where it lives and what it connects to
- [Pricing and limits](pricing-and-limits.md) — published prices on 2027-01-02 and documented limits
- [Getting started](getting-started.md) — a safe first-week plan
- [Prompts](prompts.md) — original ready-to-copy prompts for OpenHands
- [Templates](templates.md) — original delegation and review templates
- [Checklists](checklists.md) — original checklists before, during and after delegation
- [Safety and privacy](safety-and-privacy.md) — trust boundary, approvals and data hygiene
- [Sources](sources.md) — official links and sources checked

## Expanded reference library

Original, OpenHands-specific material: 933 files in total — 10 overview pages, 66 category indexes and 857 library items. Illustrative examples and case studies are labelled as such; unconfirmed claims are marked NOT VERIFIED.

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

Measured counts: recount with `find agents/openhands -type f | wc -l` from the repository root.

## Official links

- [Official site](https://www.openhands.dev)
- [GitHub repository](https://github.com/OpenHands/OpenHands)
- [Documentation](https://docs.openhands.dev)
- [Pricing](https://www.openhands.dev/pricing)
