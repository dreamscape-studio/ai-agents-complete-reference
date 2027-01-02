# Town — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

**Overview** | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-30. Not affiliated with Town or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## What it is

Town gives each user a named assistant with its own @town.com email address. It connects to your mail, calendar and work tools, learns your contacts, priorities and writing style, and performs or prepares tasks subject to permissions you set. It is positioned mainly for workplace administration rather than general consumer errands.

| Field | Detail |
|---|---|
| Official name | Town |
| Maker | Town.com, Inc. (co-founded by Jean-Denis Greze and Tony Vincent); the assistant is called a Townie |
| Type | Hosted work-focused personal assistant/agent, one per user, with team plans |
| GitHub repository | No official public product repository found as of 2026-12-25 |
| Checked | 2026-12-30 |

## Documented capabilities at a glance

- Read, search, label, archive, draft and send email
- View calendars, check availability, schedule and manage meetings
- Find and read documents, search the web
- Inbox triage, morning briefings, meeting briefings and follow-up tracking
- Recurring routines (daily schedules on Starter; all trigger types and unlimited custom routines on Pro and above)
- Person-research lookups with monthly caps by plan

Full list with workflow patterns: [capabilities.md](capabilities.md).

## Strengths

- Own email identity for the assistant
- Approval/permissions model
- Broad work-tool integrations
- Routines and briefings
- Training off by default according to Town; SOC 2 Type II claimed

## Honest limits

- Credit metering makes real monthly cost hard to predict; per-task credit cost is not published in sources checked
- Free tier is tightly capped; custom routines/triggers and assistant collaboration are paywalled
- Sign-in documented mainly via Google/Microsoft accounts
- Cloud-hosted; no self-hosted option documented
- Data is exposed to connected mail/calendar/tools and model providers even with training off

Full pricing and limits: [pricing-and-limits.md](pricing-and-limits.md).

## In this section

- [Capabilities](capabilities.md) — documented capabilities and how to delegate well
- [Channels and integrations](channels-and-integrations.md) — where it lives and what it connects to
- [Pricing and limits](pricing-and-limits.md) — published prices on 2026-12-30 and documented limits
- [Getting started](getting-started.md) — a safe first-week plan
- [Prompts](prompts.md) — original ready-to-copy prompts for Town
- [Templates](templates.md) — original delegation and review templates
- [Checklists](checklists.md) — original checklists before, during and after delegation
- [Safety and privacy](safety-and-privacy.md) — trust boundary, approvals and data hygiene
- [Sources](sources.md) — official links and sources checked

## Expanded library (measured counts)

Original MIT-licensed material written for Town's documented model — one Townie per user with its own @town.com address, work mail/calendar/tools, routines, credits and plan gates. Counts below are content files per category, measured 2026-12-25 with `scripts/count_reference.py`; each category also has its own `README.md` index. Total: 625 files in `agents/town/` (measured 2026-12-25).

| Category | Count | Index |
|---|---:|---|
| Skills | 60 | [skills/README.md](skills/README.md) |
| Prompts | 40 | [prompts/README.md](prompts/README.md) |
| Templates | 40 | [templates/README.md](templates/README.md) |
| Scripts (safe stdlib Python, `--help`) | 20 | [scripts/README.md](scripts/README.md) |
| Bundles | 10 | [bundles/README.md](bundles/README.md) |
| Examples | 16 | [examples/README.md](examples/README.md) |
| Checklists | 16 | [checklists/README.md](checklists/README.md) |
| Glossaries | 8 | [glossaries/README.md](glossaries/README.md) |
| Decision trees | 8 | [decision-trees/README.md](decision-trees/README.md) |
| Rubrics | 8 | [rubrics/README.md](rubrics/README.md) |
| Playbooks | 10 | [playbooks/README.md](playbooks/README.md) |
| Case studies (illustrative) | 6 | [case-studies/README.md](case-studies/README.md) |
| Comparisons | 6 | [comparisons/README.md](comparisons/README.md) |
| Troubleshooting | 10 | [troubleshooting/README.md](troubleshooting/README.md) |
| Message packs | 6 | [message-packs/README.md](message-packs/README.md) |
| Study plans | 5 | [study-plans/README.md](study-plans/README.md) |
| Interview kits | 5 | [interview-kits/README.md](interview-kits/README.md) |
| Worksheets | 8 | [worksheets/README.md](worksheets/README.md) |

Scripts are local planning/measurement helpers only; they do not call Town, need no credentials and use only the Python standard library.


## Second expansion (2026-12-25)

227 new files added in this expansion (215 content items plus 12 new category index READMEs), taking this section from 310 to 625 files. All material is original, English-only and MIT-licensed; unconfirmed capabilities are marked NOT VERIFIED.

### New categories (119 items + 12 indexes)

| Category | Items | Index |
|---|---:|---|
| Workflows | 15 | [workflows/README.md](workflows/README.md) |
| Integrations | 12 | [integrations/README.md](integrations/README.md) |
| Automations | 12 | [automations/README.md](automations/README.md) |
| Evaluations | 10 | [evaluations/README.md](evaluations/README.md) |
| Migration Guides | 8 | [migration-guides/README.md](migration-guides/README.md) |
| Accessibility | 8 | [accessibility/README.md](accessibility/README.md) |
| Localization | 8 | [localization/README.md](localization/README.md) |
| Security Audits | 10 | [security-audits/README.md](security-audits/README.md) |
| Cost Models | 8 | [cost-models/README.md](cost-models/README.md) |
| Failure Modes | 10 | [failure-modes/README.md](failure-modes/README.md) |
| User Journeys | 10 | [user-journeys/README.md](user-journeys/README.md) |
| Data Exports | 8 | [data-exports/README.md](data-exports/README.md) |

### Expanded existing categories (96 new items)

| Category | New | Total now | Index |
|---|---:|---:|---|
| Skills | 20 | 80 | [skills/README.md](skills/README.md) |
| Prompts | 20 | 60 | [prompts/README.md](prompts/README.md) |
| Templates | 20 | 60 | [templates/README.md](templates/README.md) |
| Examples | 10 | 26 | [examples/README.md](examples/README.md) |
| Checklists | 10 | 26 | [checklists/README.md](checklists/README.md) |
| Playbooks | 8 | 18 | [playbooks/README.md](playbooks/README.md) |
| Troubleshooting | 8 | 18 | [troubleshooting/README.md](troubleshooting/README.md) |

| [health-and-wellbeing](health-and-wellbeing/README.md) | 10 |
| [home-and-family](home-and-family/README.md) | 10 |
| [shopping-and-errands](shopping-and-errands/README.md) | 10 |
| [social-and-community](social-and-community/README.md) | 10 |

## Official links

- [Product](https://www.town.com/lp/ai-assistant-for-work)
- [Docs](https://www.town.com/docs/getting-started)
- [Pricing](https://www.town.com/pricing)
- [Plans docs](https://www.town.com/docs/billing/plans)

## v14.0.0 expansion (2026-12-26)

44 new files: four new categories — [benchmarks](benchmarks/README.md),
[governance](governance/README.md), [onboarding](onboarding/README.md) and
[support](support/README.md) — 10 items each plus indexes, written for
Town's documented shape and tied to its existing skills.

All 66 categories in this reference, including the v20.0.0 additions [search-and-retrieval](search-and-retrieval/README.md), [task-and-goal-management](task-and-goal-management/README.md), [email-and-inbox-workflows](email-and-inbox-workflows/README.md) and [writing-and-creativity](writing-and-creativity/README.md), are indexed in their own folders.

After later daily expansions this section has since grown to 889 files (measured 2027-01-01); totals quoted above are the dated expansion snapshot.
