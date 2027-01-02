# Gemini Spark — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

**Overview** | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-29. Not affiliated with Google. Gemini Spark was renamed Task / Tasks in Gemini according to Google's help page; this folder keeps the launch name for findability. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.


Gemini Spark is Google's personal AI agent announced at Google I/O on 19 May 2026: a 24/7 agent inside the Gemini app that takes action on the user's behalf, under the user's direction, across Google services such as Gmail, Docs, and Slides, running in the cloud so it keeps working when the laptop is closed or the phone is locked. Google's help page now says Spark was renamed **Task** (Tasks in Gemini), found via the Chat/Task toggle by the prompt box, with existing tasks and schedules preserved. This folder keeps the launch name, Gemini Spark, so readers searching either name land here, and uses "Task" for current behaviour.

| Field | Detail |
|---|---|
| Official name | Gemini Spark at launch (19 May 2026); renamed Task / Tasks in Gemini (Google help page, checked 2026-12-29) |
| Maker | Google |
| Type | Managed cloud personal agent inside the Gemini app (mobile, Mac, web) |
| Launch access | Trusted testers, then beta for Google AI Ultra subscribers in the US |
| Later access | AI Pro and Ultra in over 160 countries by August 2026; free rollout in six countries on 17 November 2026 (official blog) |
| GitHub repository | No official public product repository found as of 2026-12-25; no star count claimed |
| Checked | 2026-12-29 |

## Documented capabilities at a glance

- Background multi-step tasks, recurring or event-triggered schedules, and reusable skills (what / when / how)
- Google Workspace actions: Gmail search, summarise, draft, label; Calendar check, RSVP, schedule, reschedule; Drive search and file management; Docs, Sheets, Slides create and edit, including comments; Keep notes and lists; Google Tasks management
- Wider Google services: Contacts, Gemini Notebook, Photos, YouTube, Search services (Finance, Flights, Hotels, Maps), Google Pay and Wallet
- Third-party connected apps (Google said more than 60 popular apps in November 2026) and custom apps via MCP server URLs
- Web work through local Chrome auto browse on desktop or a remote cloud browser, with takeover pauses
- File generation (documents, spreadsheets, presentations, PDFs, code, images, and more) and Canvas editing
- US-starting advanced features from November 2026: phone calls to businesses, RCS texting, forwarding email to gemini@google.com, Google Pay checkout with a spending cap

## Strengths

- Native depth where Gmail, Calendar, and Drive already hold the user's life; zero-setup Workspace connection once enabled
- True background running on per-account cloud virtual machines, not tied to an open tab
- Approval design: sensitive actions pause for confirmation; routine steps can be always-allowed
- Distribution: moved from Ultra-only beta to Pro/Ultra in 160+ countries and a free rollout within months

## Honest limits

- Personal Google Account only for tasks; work and school accounts are not supported for now
- Not available in the European Economic Area, Nigeria, Switzerland, or the United Kingdom per Google's help page
- Experimental: Google warns it can make mistakes, and prompt injection is a documented risk
- Compute-based usage limits and a 15 running-task cap; exact per-plan allowances are NOT VERIFIED here
- Names and surfaces changed repeatedly in 2026 (Spark to Task); expect further change

## Collections in this folder

- [Skills](skills/README.md) — 80 reusable skill definitions
- [Prompts](prompts/README.md) — 60 copy-ready prompts
- [Templates](templates/README.md) — 60 fill-in delegation templates
- [Scripts](scripts/README.md) — 20 safe offline Python utilities
- [Bundles](bundles/README.md) — 10 themed packs
- [Examples](examples/README.md), [Checklists](checklists/README.md), [Playbooks](playbooks/README.md), [Worksheets](worksheets/README.md)
- [Glossaries](glossaries/README.md), [Decision trees](decision-trees/README.md), [Rubrics](rubrics/README.md)
- [Case studies](case-studies/README.md) (illustrative), [Comparisons](comparisons/README.md) (dated), [Troubleshooting](troubleshooting/README.md)
- [Message packs](message-packs/README.md), [Study plans](study-plans/README.md), [Interview kits](interview-kits/README.md)

## Expansion library (2026-12-25)

Original, unofficial, MIT-licensed expansion for Gemini Spark: 215 new content items plus 12 new category indexes (227 new files), each item stating when to use it, inputs, steps, an approval gate, evidence of completion, and limits with NOT VERIFIED items. Counts below are measured from the files in this folder; category indexes are not counted in item totals.

| Category | Items | Index |
|---|---:|---|
| workflows | 15 | [workflows/README.md](workflows/README.md) |
| integrations | 12 | [integrations/README.md](integrations/README.md) |
| automations | 12 | [automations/README.md](automations/README.md) |
| evaluations | 10 | [evaluations/README.md](evaluations/README.md) |
| migration-guides | 8 | [migration-guides/README.md](migration-guides/README.md) |
| accessibility | 8 | [accessibility/README.md](accessibility/README.md) |
| localization | 8 | [localization/README.md](localization/README.md) |
| security-audits | 10 | [security-audits/README.md](security-audits/README.md) |
| cost-models | 8 | [cost-models/README.md](cost-models/README.md) |
| failure-modes | 10 | [failure-modes/README.md](failure-modes/README.md) |
| user-journeys | 10 | [user-journeys/README.md](user-journeys/README.md) |
| data-exports | 8 | [data-exports/README.md](data-exports/README.md) |
| skills | 80 | [skills/README.md](skills/README.md) |
| prompts | 60 | [prompts/README.md](prompts/README.md) |
| templates | 60 | [templates/README.md](templates/README.md) |
| examples | 26 | [examples/README.md](examples/README.md) |
| checklists | 26 | [checklists/README.md](checklists/README.md) |
| playbooks | 18 | [playbooks/README.md](playbooks/README.md) |
| troubleshooting | 18 | [troubleshooting/README.md](troubleshooting/README.md) |

## v14.0.0 expansion (2026-12-26)

44 new files: four new categories — [benchmarks](benchmarks/README.md),
[governance](governance/README.md), [onboarding](onboarding/README.md) and
[support](support/README.md) — 10 items each plus indexes, written for
Gemini Spark's documented shape and tied to its existing skills.

All 66 categories in this reference, including the v20.0.0 additions [search-and-retrieval](search-and-retrieval/README.md), [task-and-goal-management](task-and-goal-management/README.md), [email-and-inbox-workflows](email-and-inbox-workflows/README.md) and [writing-and-creativity](writing-and-creativity/README.md), are indexed in their own folders.
| [health-and-wellbeing](health-and-wellbeing/README.md) | 10 |
| [home-and-family](home-and-family/README.md) | 10 |
| [shopping-and-errands](shopping-and-errands/README.md) | 10 |
| [social-and-community](social-and-community/README.md) | 10 |
