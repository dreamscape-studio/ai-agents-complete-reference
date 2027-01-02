# NextChat — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2027-01-01. Not affiliated with NextChat or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## What it is

NextChat is a widely forked open-source AI chat client that talks to many hosted providers (OpenAI, Anthropic, Google Gemini, DeepSeek and others) as well as self-deployed local models, with prompt-template masks, plugins, artifacts, PWA/desktop/mobile clients and optional MCP support. It is MIT-licensed and typically self-deployed on Vercel or Docker with your own API keys, or used through the vendor's hosted service. WARNING: the latest tagged release, v2.16.1 (2025-07-29), predates an October 2026 fix on the main branch for unauthenticated MCP server actions, so the tagged release must not be deployed as-is with MCP enabled. Checked 2027-01-01; unconfirmed claims are marked NOT VERIFIED.

| Field | Detail |
|---|---|
| Official name | NextChat |
| Maker | NextChat (ChatGPTNextWeb) |
| Type | Open-source multi-provider AI chat client for web, desktop and mobile: one-click or Docker deployment with your own API keys, prompt masks, plugins, artifacts and optional MCP — with a stale-release security warning (see limits) |
| GitHub repository | https://github.com/ChatGPTNextWeb/NextChat — 88,968 stars and 58,026 forks, measured 2027-01-01; licence: MIT; latest tagged release v2.16.1 (2025-07-29), which is STALE relative to main: the unauthenticated-MCP fix merged to main on 2026-10-20 (PR #6889, hardened by PR #6921) is in no tagged release as of 2027-01-01 |
| Checked | 2027-01-01 |

## Documented capabilities at a glance

- Multi-provider chat: OpenAI, Azure, Anthropic, Google Gemini, DeepSeek, Groq and more via API keys
- Self-deployed model compatibility, including LocalAI and RWKV-Runner style local servers
- Masks: create, share and debug reusable prompt templates with preset context
- Plugins for network search, calculator and other APIs, plus an awesome-prompts library
- Artifacts: preview, copy and share generated content and webpages in a separate window
- Optional MCP support (ENABLE_MCP) with an MCP market, gated by the access code on current main
- Markdown, LaTeX, Mermaid and code highlighting with streaming responses
- Responsive PWA with dark mode, compact desktop clients, and an iOS app
- Chat history stored locally in the browser, with optional WebDAV/Upstash synchronisation
- Access-code protection (CODE) and custom model lists via environment variables

Full list with workflow patterns: [capabilities.md](capabilities.md).

## Strengths

- Huge install base and fork count mean deployment recipes exist for almost every platform
- One client covers many providers and local models, so switching models is a settings change
- Masks and plugins make repeatable prompt workflows shareable across a team
- Local browser storage by default keeps chat history off the server in simple deployments

## Honest limits

- DO NOT DEPLOY AS-IS: tagged release v2.16.1 (2025-07-29) does not contain the October 2026 fix for unauthenticated MCP server actions (issue #6757, PR #6889 merged 2026-10-20); deploy a current main build with CODE set, or keep MCP disabled, and get explicit approval before any public deployment
- Release cadence is a risk in itself: no tagged release since 2025-07-29 while main keeps changing, so pinning to a release and tracking main are both maintenance burdens
- Access control is a shared access code, not per-user accounts; anyone with the code can spend your API keys
- Your API keys sit in deployment environment variables; a leaked deployment or fork can expose provider billing
- Hosted SaaS and enterprise pricing are NOT VERIFIED from official text checked 2027-01-01; do not quote prices without checking

Full pricing and limits: [pricing-and-limits.md](pricing-and-limits.md).

## In this section

- [Capabilities](capabilities.md) — documented capabilities and how to delegate well
- [Channels and integrations](channels-and-integrations.md) — where it lives and what it connects to
- [Pricing and limits](pricing-and-limits.md) — published prices on 2027-01-01 and documented limits
- [Getting started](getting-started.md) — a safe first-week plan
- [Prompts](prompts.md) — original ready-to-copy prompts for NextChat
- [Templates](templates.md) — original delegation and review templates
- [Checklists](checklists.md) — original checklists before, during and after delegation
- [Safety and privacy](safety-and-privacy.md) — trust boundary, approvals and data hygiene
- [Sources](sources.md) — official links and sources checked

## Expanded reference library

Original, NextChat-specific material: 933 files in total — 10 overview pages, 66 category indexes and 857 library items. Illustrative examples and case studies are labelled as such; unconfirmed claims are marked NOT VERIFIED.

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

Measured counts: recount with `find agents/nextchat -type f | wc -l` from the repository root.

## Official links

- [Official site](https://nextchat.club)
- [GitHub repository](https://github.com/ChatGPTNextWeb/NextChat)
- [Latest tagged release v2.16.1 (stale pin)](https://github.com/ChatGPTNextWeb/NextChat/releases/tag/v2.16.1)
- [Unauthenticated MCP issue #6757](https://github.com/ChatGPTNextWeb/NextChat/issues/6757)
