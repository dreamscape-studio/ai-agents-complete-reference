# OpenClaw — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

**Overview** | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with OpenClaw or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## What it is

OpenClaw is software you install and run yourself, centred on a long-running Gateway that connects an AI agent to chat channels, devices, tools, skills and a workspace. It can use a hosted-model account/API key or a local model. Unlike closed services, operation, configuration, data location and security hardening are principally the operator's responsibility.

| Field | Detail |
|---|---|
| Official name | OpenClaw |
| Maker | OpenClaw project / OpenClaw Foundation (originally created by Peter Steinberger per secondary sources) |
| Type | Open-source, self-hosted personal-agent platform (MIT) |
| GitHub repository | [openclaw/openclaw](https://github.com/openclaw/openclaw) — 397,066 stars, 83,308 forks, MIT, measured 2026-12-30 via GitHub API |
| Checked | 2026-12-25 |

## Documented capabilities at a glance

- Self-hosted Gateway service
- Web Control UI/dashboard and terminal interface
- Multiple agents or an agent team
- Browser, command execution, web search, skills and plugins
- Workspace files and memory
- Scheduled/background operation through the Gateway

Full list with workflow patterns: [capabilities.md](capabilities.md).

## Strengths

- Open source and self-hostable
- Model choice, including local models
- Broad channel, skill, plugin and automation ecosystem
- You control the host, workspace, configuration and data location
- Very large public community (see GitHub stars below)

## Honest limits

- You own installation, updates, configuration, backups and security hardening
- Broad host/account access means mistakes or compromise can affect files, credentials, messages and connected services
- Prompt injection through email, webpages and messages is a documented risk
- Third-party skills are executable supply-chain risk and have included malicious submissions per security reporting
- Exposing the Gateway beyond a trusted network without strong authentication is dangerous

Full pricing and limits: [pricing-and-limits.md](pricing-and-limits.md).

## In this section

- [Capabilities](capabilities.md) — documented capabilities and how to delegate well
- [Channels and integrations](channels-and-integrations.md) — where it lives and what it connects to
- [Pricing and limits](pricing-and-limits.md) — published prices on 2026-12-25 and documented limits
- [Getting started](getting-started.md) — a safe first-week plan
- [Prompts](prompts.md) — original ready-to-copy prompts for OpenClaw
- [Templates](templates.md) — original delegation and review templates
- [Checklists](checklists.md) — original checklists before, during and after delegation
- [Safety and privacy](safety-and-privacy.md) — trust boundary, approvals and data hygiene
- [Sources](sources.md) — official links and sources checked

## Expanded collections

Original operator material specific to self-hosting OpenClaw: hardening, backups, model routing, chat-channel setup and skill vetting. Counts below are measured from the files in this section.

| Collection | Count | What it is |
|---|---:|---|
| [Skills](skills/README.md) | 80 | operator skills for self-hosting, hardening, backups, model routing, chat-channel setup and skill vetting |
| [Prompts](prompts/README.md) | 60 | ready-to-copy operator prompts |
| [Templates](templates/README.md) | 60 | operator records and registers |
| [Scripts](scripts/README.md) | 20 | safe standard-library Python utilities, each with --help |
| [Bundles](bundles/README.md) | 10 | curated packs by operator situation |
| [Examples](examples/README.md) | 26 | worked operator scenarios |
| [Checklists](checklists/README.md) | 26 | install, channel, skill, update and incident checklists |
| [Glossaries](glossaries/README.md) | 8 | plain-English operator vocabulary |
| [Decision trees](decision-trees/README.md) | 8 | structured operator decisions |
| [Rubrics](rubrics/README.md) | 8 | maturity rubrics with evidence |
| [Playbooks](playbooks/README.md) | 18 | phased playbooks with checkpoints |
| [Case studies](case-studies/README.md) | 6 | illustrative composite stories |
| [Comparisons](comparisons/README.md) | 6 | criteria-based comparisons |
| [Troubleshooting](troubleshooting/README.md) | 18 | symptom-first repair guides |
| [Message packs](message-packs/README.md) | 6 | disclosure, approval and incident messages |
| [Study plans](study-plans/README.md) | 5 | weekly operator study plans |
| [Interview kits](interview-kits/README.md) | 5 | role questions and practical tasks |
| [Worksheets](worksheets/README.md) | 8 | paper calculators with worked examples |

Total expanded items: 282 before the 2026-12-25 expansion; see below, plus one index README per collection.


## Expansion collections (added 2026-12-25)

227 new original files: 119 entries in 12 new categories (plus 12 index READMEs) and 96 entries expanding existing categories (skills +20, prompts +20, templates +20, examples +10, checklists +10, playbooks +8, troubleshooting +8). Each entry states when to use it, inputs, steps, an approval gate, evidence of done, and limits with NOT VERIFIED where unconfirmed.

- [Workflows](workflows/README.md) (15)
- [Integrations](integrations/README.md) (12)
- [Automations](automations/README.md) (12)
- [Evaluations](evaluations/README.md) (10)
- [Migration Guides](migration-guides/README.md) (8)
- [Accessibility](accessibility/README.md) (8)
- [Localization](localization/README.md) (8)
- [Security Audits](security-audits/README.md) (10)
- [Cost Models](cost-models/README.md) (8)
- [Failure Modes](failure-modes/README.md) (10)
- [User Journeys](user-journeys/README.md) (10)
- [Data Exports](data-exports/README.md) (8)
| [health-and-wellbeing](health-and-wellbeing/README.md) | 10 |
| [home-and-family](home-and-family/README.md) | 10 |
| [shopping-and-errands](shopping-and-errands/README.md) | 10 |
| [social-and-community](social-and-community/README.md) | 10 |

## Official links

- [Homepage](https://openclaw.ai/)
- [Documentation](https://docs.openclaw.ai/start/getting-started)
- [GitHub repository](https://github.com/openclaw/openclaw)

## v14.0.0 expansion (2026-12-26)

44 new files: four new categories — [benchmarks](benchmarks/README.md),
[governance](governance/README.md), [onboarding](onboarding/README.md) and
[support](support/README.md) — 10 items each plus indexes, written for
OpenClaw's documented shape and tied to its existing skills.

All 66 categories in this reference, including the v20.0.0 additions [search-and-retrieval](search-and-retrieval/README.md), [task-and-goal-management](task-and-goal-management/README.md), [email-and-inbox-workflows](email-and-inbox-workflows/README.md) and [writing-and-creativity](writing-and-creativity/README.md), are indexed in their own folders.
