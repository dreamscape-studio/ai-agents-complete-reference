# OpenAI dots — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

**Overview** | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-29. Not affiliated with OpenAI. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. OpenAI writes the product name in lowercase: dots; one agent is a dot.


## What it is

Dots are OpenAI's always-on personal agents inside ChatGPT, introduced at
DevDay on 2026-09-29 and expanded in December 2026. You give a dot a goal or
an ongoing responsibility rather than a single question; it keeps working
between conversations on its own cloud computer with its own browser, uses
the apps you connect, remembers context, and returns for decisions that need
your judgment. OpenAI's December 14, 2026 update says dots are available
globally on ChatGPT Plus, Pro, and all Business plans, including the EEA, UK,
and Switzerland, and are on by default in ChatGPT Enterprise workspaces
(subject to the eligibility details in [pricing-and-limits.md](pricing-and-limits.md)).

| Field | Detail |
|---|---|
| Official name | dots (lowercase); one agent is a dot |
| Maker | OpenAI |
| Type | Hosted always-on personal agent inside ChatGPT, with its own cloud computer and browser |
| Launched | 2026-09-29 (DevDay), initially Pro and Business Premium in eligible markets, Enterprise beta |
| Models (documented) | GPT-6 Astra at launch; GPT-6.1 Terra added 2026-11-03; Plus dots powered predominantly by GPT-6.2 Sol per the 2026-12-01 system card |
| GitHub repository | No official public product repository found as of 2026-12-25; no star count is claimed. An unrelated third-party repository also named "dots" exists and is not OpenAI's product |
| Checked | 2026-12-29 |

## Documented capabilities at a glance

- Ongoing goals and multi-project work between conversations, followed in Activity View
- Its own cloud computer and browser; optional, off-by-default access to your local computer
- Connected apps through ChatGPT plugins (over 4,000 apps claimed at launch)
- Proactive research: read-only background review of connected apps, saving private notes
- Scheduled reminders and recurring checks; pause/resume per task
- Custom Rules / custom instructions: allow, require approval, or block actions
- Auto-review: a separate check of planned actions against your instructions and safety rules
- Reachable in ChatGPT (desktop, web, mobile), Slack, and by voice call in ChatGPT; texting in limited beta; a dot can have its own email address on Plus, Pro, and Business (rolling out)
- Delegation to ChatGPT Work and Codex tasks, including Codex cloud environments you set up
- Specialist dots for organizations: preview/pilots with their own identity and credentials

Full list with workflow patterns: [capabilities.md](capabilities.md).

## Strengths

- Continuity: one named agent holds goals, memory, and preferences across channels
- Real execution surface (cloud computer, browser, connected apps), not only chat answers
- Approval model is explicit: built-in rules, your Custom Rules, and auto-review
- Included with Plus, Pro, and Business plans rather than sold as a separate add-on on self-serve plans
- Work is inspectable: Activity View, task timelines, and the dot's own computer can be opened

## Honest limits

- Dots can still make mistakes; OpenAI itself says to review consequential work
- Usage allowances for deeper work are not published as exact numbers; Plus has a temporarily raised daily limit that may go down
- Availability is rolling out gradually and varies by plan, age (18+ on Plus/Pro), region, workspace, and residency settings
- Disconnecting an app stops new sharing but does not erase what the dot already learned; deleting the dot is the documented reset for its own memories
- Proactive research cannot be switched off separately by Enterprise admins, per the Help Center
- Microsoft Teams was named at launch, but the December expansion material and Help Center setup guidance checked here centre on ChatGPT and Slack; current Teams availability is NOT VERIFIED
- Specialist dots are a preview/pilot, not a generally available self-serve product; terms are NOT VERIFIED

Full pricing and limits: [pricing-and-limits.md](pricing-and-limits.md).

## In this section

- [Capabilities](capabilities.md) — documented capabilities and how to delegate well
- [Channels and integrations](channels-and-integrations.md) — where it lives and what it connects to
- [Pricing and limits](pricing-and-limits.md) — published plan prices on 2026-12-25 and documented limits
- [Getting started](getting-started.md) — a safe first-week plan
- [Prompts](prompts.md) — original ready-to-copy prompts for your dot
- [Templates](templates.md) — original delegation and review templates
- [Checklists](checklists.md) — original checklists before, during and after delegation
- [Safety and privacy](safety-and-privacy.md) — trust boundary, approvals and data hygiene
- [Sources](sources.md) — official links and sources checked

## Collections in this folder

- [Skills](skills/README.md) (80) · [Prompts](prompts/README.md) (60) · [Templates](templates/README.md) (60) · [Scripts](scripts/README.md) (20)
- [Bundles](bundles/README.md) (10) · [Examples](examples/README.md) (26) · [Checklists](checklists/README.md) (26)
- [Glossaries](glossaries/README.md) (8) · [Decision trees](decision-trees/README.md) (8) · [Rubrics](rubrics/README.md) (8)
- [Playbooks](playbooks/README.md) (18) · [Case studies](case-studies/README.md) (6, illustrative) · [Comparisons](comparisons/README.md) (6)
- [Troubleshooting](troubleshooting/README.md) (18) · [Message packs](message-packs/README.md) (6)
- [Study plans](study-plans/README.md) (5) · [Interview kits](interview-kits/README.md) (5) · [Worksheets](worksheets/README.md) (8)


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

- [Introducing dots](https://openai.com/index/introducing-dots/)
- [Safety, security, and privacy in dots](https://openai.com/index/how-we-build-safety-security-and-privacy-into-dots/)
- [Dots for Business](https://openai.com/business/dots/)
- [Getting started with your dot (Help Center)](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot)
- [ChatGPT pricing](https://chatgpt.com/pricing/)

## v14.0.0 expansion (2026-12-26)

44 new files: four new categories — [benchmarks](benchmarks/README.md),
[governance](governance/README.md), [onboarding](onboarding/README.md) and
[support](support/README.md) — 10 items each plus indexes, written for
OpenAI dots's documented shape and tied to its existing skills.

All 66 categories in this reference, including the v20.0.0 additions [search-and-retrieval](search-and-retrieval/README.md), [task-and-goal-management](task-and-goal-management/README.md), [email-and-inbox-workflows](email-and-inbox-workflows/README.md) and [writing-and-creativity](writing-and-creativity/README.md), are indexed in their own folders.
