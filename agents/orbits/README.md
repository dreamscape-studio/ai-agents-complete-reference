# Orbits — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

**Overview** | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-29. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording under the repository MIT licence; no vendor text is copied.

## What it is

Orbits is a household-management app for iOS and Android built by Nemus AI, Inc. Its assistant is called Bit. A household works in a shared **Home** space (calendars, lists, meals, chores, pets, upkeep and records) while each person keeps a private **You** space (personal events, reminders, notes and lists). A **Today** screen combines both. Bit can be reached by chat inside the app, by direct text message, and inside a family group chat, and confirmed results stay organised in the app.

Beyond the household, official material describes Bit coordinating with people outside the home: restaurant reservation phone calls, home-service providers and quote gathering (for example roofing or HVAC), babysitter coordination, web browsing, signing in to authorised accounts and making authorised purchases. The approval boundary for those outward actions is described inconsistently across official pages, so treat it as NOT VERIFIED and keep explicit approval gates (see [safety-and-privacy.md](safety-and-privacy.md)).

| Field | Detail |
|---|---|
| Official name | Orbits; assistant named Bit |
| Maker | Nemus AI, Inc.; founded by Nomaan Ahmed (CEO) and Erik Tillberg (CTO); Toronto and San Francisco per the company announcement |
| Type | Managed household app plus text/group-chat agent; shared Home and private You spaces |
| Platforms | iOS and Android; App Store listing checked 2026-12-29 showed version 1.0.95, English, iOS 16.4 or later |
| Funding | Nearly $2 million USD (about $2.6 million CAD) pre-seed announced 2026-09-16 (a16z Speedrun, N49P, Garage Capital and angels) |
| GitHub repository | No official public product repository found as of 2026-12-25; no star count is claimed |
| Checked | 2026-12-29 |

## Documented capabilities at a glance

- Shared household calendar syncing Apple Calendar (iCloud), Google Calendar and Microsoft Outlook, with conflict detection and member assignment
- Household email intelligence for Apple Mail, Gmail and Outlook: appointments, deliveries, school changes and bills proposed as events, tasks or reminders for approval
- Smart grocery, to-do and custom lists with sections; grocery handoff to Instacart
- Meal planning (breakfast, lunch, dinner), stored recipes, grocery-list build, follow-up check-ins
- Recurring chores with assignment, due/overdue views, completion history and digest reminders
- Home records: appliances, vehicles, property, warranties, repairs and service providers
- Pet profiles with vet, vaccine and medication reminders; personal or shared notes; weather and iOS widgets
- Daily briefing at a configurable time; proactive recommendations the user approves or dismisses
- Restaurant reservation calls after the user confirms details; service requests and quote coordination across many trades
- Press-announced real-world execution: web browsing, authorised account sign-in and purchases, appointment rescheduling

Full list with delegation patterns: [capabilities.md](capabilities.md).

## Strengths

- One shared household system of record instead of separate calendar, list, meal, chore and maintenance apps
- Bit meets the family in text and group chat, not only inside the app
- Explicit Home (shared) versus You (private) visibility split
- Email and calendar connections target the places school, bill and delivery changes actually arrive
- Outward coordination (calls, providers, quotes) is a documented part of the product, not only planning

## Honest limits

- Pricing signals conflict: the homepage says joining now is free and stays free, while the App Store listing says described features require a subscription and lists memberships at $3.99, $9.99 and $89.99 (periods NOT VERIFIED from the listing fetched)
- Autonomy wording conflicts: the 2026-09-16 announcement says Bit executes tasks automatically, while the product documentation and privacy policy say actions are proposed for review and approval and Orbits is not a fully autonomous agent
- No public agent API is offered, so other software cannot create or modify Orbits data
- Text features process registered phone numbers only; unregistered numbers are stated to be neither read nor stored
- Terms require users to be at least 18; household-member consent is the account holder's responsibility
- Independent security audit, exact usage limits, country availability and Android listing details are NOT VERIFIED

## In this section

- [Capabilities](capabilities.md) — documented capabilities and how to delegate well
- [Channels and integrations](channels-and-integrations.md) — app, text, group chat, email, calendar and Instacart
- [Pricing and limits](pricing-and-limits.md) — the conflicting free/subscription picture, dated 2026-12-25
- [Getting started](getting-started.md) — a safe first-week plan for one household
- [Prompts](prompts.md) — original ready-to-copy prompts for Bit
- [Templates](templates.md) — original household delegation and review templates
- [Checklists](checklists.md) — original checklists before, during and after delegation
- [Safety and privacy](safety-and-privacy.md) — approvals, registered numbers, connected accounts and deletion
- [Sources](sources.md) — official links and sources checked

## Library inside this folder

- [Skills](skills/README.md) — 80 household workflow skills
- [Prompts library](prompts/README.md) — 60 prompts
- [Templates library](templates/README.md) — 60 templates
- [Scripts](scripts/README.md) — 20 safe offline helper scripts
- [Bundles](bundles/README.md) — 10 household bundles
- [Examples](examples/README.md) — 26 worked examples
- [Checklists library](checklists/README.md) — 26 checklists
- [Glossaries](glossaries/README.md) — 8 glossaries
- [Decision trees](decision-trees/README.md) — 8 decision trees
- [Rubrics](rubrics/README.md) — 8 rubrics
- [Playbooks](playbooks/README.md) — 18 playbooks
- [Case studies](case-studies/README.md) — 6 illustrative case studies
- [Comparisons](comparisons/README.md) — 6 fair, dated comparisons
- [Troubleshooting](troubleshooting/README.md) — 18 troubleshooting guides
- [Message packs](message-packs/README.md) — 6 message packs
- [Study plans](study-plans/README.md) — 5 study plans
- [Interview kits](interview-kits/README.md) — 5 interview kits
- [Worksheets](worksheets/README.md) — 8 worksheets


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

- [Homepage](https://tryorbits.com/)
- [Install](https://tryorbits.com/install)
- [Product documentation for agents](https://tryorbits.com/llms.txt)
- [Privacy](https://tryorbits.com/privacy)
- [Terms](https://tryorbits.com/tos)
- [App Store listing](https://apps.apple.com/us/app/orbits-your-home-handled/id6751995632)

## v14.0.0 expansion (2026-12-26)

44 new files: four new categories — [benchmarks](benchmarks/README.md),
[governance](governance/README.md), [onboarding](onboarding/README.md) and
[support](support/README.md) — 10 items each plus indexes, written for
Orbits's documented shape and tied to its existing skills.

All 66 categories in this reference, including the v20.0.0 additions [search-and-retrieval](search-and-retrieval/README.md), [task-and-goal-management](task-and-goal-management/README.md), [email-and-inbox-workflows](email-and-inbox-workflows/README.md) and [writing-and-creativity](writing-and-creativity/README.md), are indexed in their own folders.
