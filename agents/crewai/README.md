# CrewAI — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2027-01-02. Not affiliated with CrewAI or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## What it is

CrewAI is an MIT-licensed Python framework for building teams of AI agents: Crews assign roles, goals and tasks to collaborating agents, and Flows add event-driven control around them. The framework is free to run on your own infrastructure with your own model keys; CrewAI AMP is the commercial platform on top, with a free Basic tier capped at 50 workflow executions a month and custom-priced Enterprise. Checked 2027-01-02; unconfirmed claims are marked NOT VERIFIED.

| Field | Detail |
|---|---|
| Official name | CrewAI |
| Maker | CrewAI, Inc. |
| Type | Open-source Python framework for multi-agent systems: role-based Crews of agents plus event-driven Flows, with the commercial CrewAI AMP platform for deployment and governance |
| GitHub repository | https://github.com/crewAIInc/crewAI — 62,472 stars measured 2027-01-02; licence: MIT; release 1.15.56; requires Python 3.10 or newer and below 3.14 |
| Checked | 2027-01-02 |

## Documented capabilities at a glance

- Crews: role-based agent teams with goals, backstories and delegated tasks
- Flows: event-driven workflows with explicit control flow around crews
- Tools and integrations: built-in and custom tools, including MCP client support
- Memory: short-term, long-term and entity memory across runs
- Knowledge sources: files and documents grounded into agent context
- Human-in-the-loop input and guardrails on task outputs
- Model choice: hosted providers or local models through LiteLLM-compatible routes
- CrewAI AMP Studio: visual builder, tracing and deployment for crews and flows
- AMP governance: SSO, RBAC, PII redaction and policies on Enterprise
- Export as MCP server from the AMP platform

Full list with workflow patterns: [capabilities.md](capabilities.md).

## Strengths

- MIT framework with no enterprise folder: the full orchestration code is open
- Crews plus Flows cover both loose delegation and deterministic control
- Large, active repository: 62,472 stars measured 2027-01-02, frequent releases
- Free AMP Basic tier lets you test deployment before any contract

## Honest limits

- Approval caution: crews can call tools and APIs autonomously — gate anything that sends, pays or deletes behind human-in-the-loop approval
- It is a developer framework: you write and maintain Python code; there is no consumer assistant app
- AMP pricing cliff: Basic stops at 50 executions/month and the next step is a custom Enterprise contract, with no published mid-tier
- Anonymous usage telemetry is collected by default in the framework; review and disable it if your policy requires
- Python version window: 3.10 or newer and below 3.14, so very new Python releases may not work yet (checked 2027-01-02)

Full pricing and limits: [pricing-and-limits.md](pricing-and-limits.md).

## In this section

- [Capabilities](capabilities.md) — documented capabilities and how to delegate well
- [Channels and integrations](channels-and-integrations.md) — where it lives and what it connects to
- [Pricing and limits](pricing-and-limits.md) — published prices on 2027-01-02 and documented limits
- [Getting started](getting-started.md) — a safe first-week plan
- [Prompts](prompts.md) — original ready-to-copy prompts for CrewAI
- [Templates](templates.md) — original delegation and review templates
- [Checklists](checklists.md) — original checklists before, during and after delegation
- [Safety and privacy](safety-and-privacy.md) — trust boundary, approvals and data hygiene
- [Sources](sources.md) — official links and sources checked

## Expanded reference library

Original, CrewAI-specific material: 933 files in total — 10 overview pages, 66 category indexes and 857 library items. Illustrative examples and case studies are labelled as such; unconfirmed claims are marked NOT VERIFIED.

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

Measured counts: recount with `find agents/crewai -type f | wc -l` from the repository root.

## Official links

- [Official site](https://crewai.com)
- [Pricing](https://crewai.com/pricing)
- [Documentation](https://docs.crewai.com)
- [GitHub repository](https://github.com/crewAIInc/crewAI)
