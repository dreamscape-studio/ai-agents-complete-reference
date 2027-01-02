# Fambot — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

**Overview** | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-30. Not affiliated with Fambot or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## What it is

Fambot connects to a family's email and calendar, identifies school and activity information, and sends parents an evening text plan for the next day. It surfaces to-dos, key dates to add, schedule changes and a week-ahead view, and parents can reply by text with questions. It is deliberately narrow: it reads and organises, and states it does not send email or edit calendars without permission.

| Field | Detail |
|---|---|
| Official name | Fambot |
| Maker | Fambot (founded by David Reich, Greg Karlin and Jason Morrow; publicly launched 2026-09-01) |
| Type | Family-logistics AI assistant for parents; email/calendar reader with daily text digest. Beta product |
| GitHub repository | No official public product repository found as of 2026-12-25 |
| Checked | 2026-12-30 |

## Documented capabilities at a glance

- Evening daily-plan text: what to do, what to bring, what is coming up; reply by text with questions
- Extract actions from school email/newsletters: permission slips, RSVPs, sign-up deadlines, early dismissal, theme days, what to wear/bring
- Key dates surfaced ready to add to calendar in one click
- Family calendar view for tomorrow and the week ahead; check off or assign tasks, add your own items
- Schedule-change detection with push notification; calendar sync/update only with permission
- Multiple kids, schools and schedules; shared family account so both parents get the same plan

Full list with workflow patterns: [capabilities.md](capabilities.md).

## Strengths

- Very focused job: school/family email to one evening plan, no forwarding or manual sorting
- Shared account for both parents
- Explicit Trust and Safety page: no sale of data, no AI training, OAuth, encryption, disconnect/delete, named subprocessors, 30-day provider deletion
- Free beta with no card; iOS, Android and web from launch

## Honest limits

- Beta product launched September 2026; pricing, limits and features can change before general availability
- Integration scope narrow or unclear: FAQ says Gmail/Google Calendar today, other material names more — NOT VERIFIED which is live for a new user
- Read-only posture: will not send email for you or edit calendar without permission; less autonomous than general agents
- Requires connecting family email/calendar with children's school and routine information
- Family email/calendar details go to AI providers in the USA, deleted within 30 days per Fambot; independent audit NOT VERIFIED

Full pricing and limits: [pricing-and-limits.md](pricing-and-limits.md).

## In this section

- [Capabilities](capabilities.md) — documented capabilities and how to delegate well
- [Channels and integrations](channels-and-integrations.md) — where it lives and what it connects to
- [Pricing and limits](pricing-and-limits.md) — published prices on 2026-12-30 and documented limits
- [Getting started](getting-started.md) — a safe first-week plan
- [Prompts](prompts.md) — original ready-to-copy prompts for Fambot
- [Templates](templates.md) — original delegation and review templates
- [Checklists](checklists.md) — original checklists before, during and after delegation
- [Safety and privacy](safety-and-privacy.md) — trust boundary, approvals and data hygiene
- [Sources](sources.md) — official links and sources checked

## Expanded reference library

Original MIT material written for Fambot's documented job — school-email triage into an evening text plan, digest tuning, two-parent coordination, and beta caution. Counts below were measured from the tree (content items, excluding each category index). Unconfirmed capabilities stay marked NOT VERIFIED in every category.

| Category | Count | What is inside |
|---|---:|---|
| [Skills](skills/README.md) | 80 | Newsletter triage, permission slips, RSVPs, digest tuning, two-parent assignment, privacy, beta exit |
| [Prompts](prompts/README.md) | 60 | Ready-to-copy text replies: bring-lists, deadline checks, missed-item reports, noise tuning |
| [Templates](templates/README.md) | 60 | Connection register, accuracy tally, trackers, handoff notes, privacy and exit sheets |
| [Scripts](scripts/README.md) | 20 | Safe offline Python utilities for digests, deadlines, assignments, conflicts, and registers |
| [Bundles](bundles/README.md) | 10 | Curated packs: new family, two-parent, multi-school, digest tuning, privacy, camp and holidays |
| [Examples](examples/README.md) | 26 | Illustrative scenarios: buried slips, early dismissal, duplicate recitals, noise diet |
| [Checklists](checklists/README.md) | 26 | Connecting accounts, evening review, Sunday scan, privacy, beta caution, exit |
| [Glossaries](glossaries/README.md) | 8 | School email, digest, logistics, privacy, calendar, activity, beta, coordination terms |
| [Decision trees](decision-trees/README.md) | 8 | Connect email, trust the digest, add key dates, assign tasks, stay or leave |
| [Rubrics](rubrics/README.md) | 8 | Digest quality, trust, coordination, privacy posture, beta readiness, value |
| [Playbooks](playbooks/README.md) | 18 | Onboarding, school-year start, busy weeks, travel handoff, incidents, exit |
| [Case studies](case-studies/README.md) | 6 | Illustrative fictional families with lessons, not measured performance |
| [Comparisons](comparisons/README.md) | 6 | Manual inbox, shared calendar, school app, general assistant, paper, forwarding |
| [Troubleshooting](troubleshooting/README.md) | 18 | Missing digest, wrong child, duplicates, sync, shared-plan divergence, pricing confusion |
| [Message packs](message-packs/README.md) | 6 | Texts to Fambot, parent coordination, school drafts, carpool, beta feedback, family notes |
| [Study plans](study-plans/README.md) | 5 | Digest literacy, privacy, coordination, beta evaluation, school systems |
| [Interview kits](interview-kits/README.md) | 5 | Evaluating Fambot, parent needs, school office, beta reflection, caregiver handoff |
| [Worksheets](worksheets/README.md) | 8 | Missed-deadline cost, evening time, digest score, balance, coverage, privacy inventory |

Total expanded content after the 2026-12-25 expansion: 497 content items plus 30 category indexes, alongside the 10 overview pages above (625 files in this section).


## Expansion categories (added 2026-12-25)

After that expansion this section held 625 files; it has since grown to 889 files (measured 2027-01-01). Twelve new categories were added, and seven existing categories were expanded. All new material is original, English-only and MIT-licensed; unconfirmed items are marked NOT VERIFIED.

- [Workflows](workflows/README.md) - 15 files plus index
- [Integrations](integrations/README.md) - 12 files plus index
- [Automations](automations/README.md) - 12 files plus index
- [Evaluations](evaluations/README.md) - 10 files plus index
- [Migration Guides](migration-guides/README.md) - 8 files plus index
- [Accessibility](accessibility/README.md) - 8 files plus index
- [Localization](localization/README.md) - 8 files plus index
- [Security Audits](security-audits/README.md) - 10 files plus index
- [Cost Models](cost-models/README.md) - 8 files plus index
- [Failure Modes](failure-modes/README.md) - 10 files plus index
- [User Journeys](user-journeys/README.md) - 10 files plus index
- [Data Exports](data-exports/README.md) - 8 files plus index

Expanded existing categories (new totals):
- [Skills](skills/README.md) - 80 files plus index (+20)
- [Prompts](prompts/README.md) - 60 files plus index (+20)
- [Templates](templates/README.md) - 60 files plus index (+20)
- [Examples](examples/README.md) - 26 files plus index (+10)
- [Checklists](checklists/README.md) - 26 files plus index (+10)
- [Playbooks](playbooks/README.md) - 18 files plus index (+8)
- [Troubleshooting](troubleshooting/README.md) - 18 files plus index (+8)

| [health-and-wellbeing](health-and-wellbeing/README.md) | 10 |
| [home-and-family](home-and-family/README.md) | 10 |
| [shopping-and-errands](shopping-and-errands/README.md) | 10 |
| [social-and-community](social-and-community/README.md) | 10 |

## Official links

- [Homepage](https://fambot.com/)
- [FAQs](https://fambot.com/faqs)
- [Trust and safety](https://fambot.com/trust-and-safety)
- [Pricing/beta explainer](https://fambot.com/post/is-fambot-free-in-2026-pricing-beta-access-and-what-parents-get-today)

## v14.0.0 expansion (2026-12-26)

44 new files: four new categories — [benchmarks](benchmarks/README.md),
[governance](governance/README.md), [onboarding](onboarding/README.md) and
[support](support/README.md) — 10 items each plus indexes, written for
Fambot's documented shape and tied to its existing skills.

All 66 categories in this reference, including the v20.0.0 additions [search-and-retrieval](search-and-retrieval/README.md), [task-and-goal-management](task-and-goal-management/README.md), [email-and-inbox-workflows](email-and-inbox-workflows/README.md) and [writing-and-creativity](writing-and-creativity/README.md), are indexed in their own folders.
