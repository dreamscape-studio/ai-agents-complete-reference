# rabbit OS3 — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

**Overview** | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-30. Not affiliated with rabbit OS3 or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## What it is

OS3 is a single conversational system that coordinates a chosen AI model, skills/memory and computers you connect. A local rabbit agent program on each connected computer lets OS3 work with that machine's files, apps and terminal, while the cloud service and model provider handle orchestration and inference. The r1 handheld becomes a voice/button entry point rather than the whole product.

| Field | Detail |
|---|---|
| Official name | rabbit OS3 |
| Maker | rabbit inc. (founded by Jesse Lyu) |
| Type | Cloud-coordinated agentic operating system / personal agent platform across web, desktop, messaging, connected computers and optional r1 hardware |
| GitHub repository | No official public product repository found as of 2026-12-25 |
| Checked | 2026-12-30 |

## Documented capabilities at a glance

- Tasks across up to 20 connected computers per account per current support/secondary reporting (earlier launch material said five; check your settings)
- Work with local files, software and terminal tools through rabbit agent on Windows, macOS and Linux
- Persistent memory/context and skills; longer tasks can continue after closing the tab per secondary reporting
- Image understanding, generation and editing; meeting notes, recordings, journal, alarms/timers/reminders on r1
- Create small native r1 programs/apps/games by describing or sketching them, preview via r1 studio
- Phone calls to standard US/Canada numbers, up to 15 minutes per call, using plan/free minutes or your own OpenAI key in custom-model mode

Full list with workflow patterns: [capabilities.md](capabilities.md).

## Strengths

- Works on your own computers/files rather than only a cloud sandbox
- Model choice/BYOK avoids single-provider lock-in
- Many entry points including optional hardware
- Free starter usage; no rabbit model charge in BYOK mode

## Honest limits

- High-privilege local agent: terminal/file/app control is powerful and risky, especially in full-access modes
- Hybrid cloud design: chats, memory and task content pass through rabbit/model provider even when execution is local
- Terms were reported in Sep 2026 as technical preview/beta not for production/regulated/safety-critical use; current status NOT VERIFIED
- Usage limits are opaque (weekly and five-hour caps, no task-equivalent allowance)
- Phone calls limited to standard US/Canada numbers, max 15 minutes

Full pricing and limits: [pricing-and-limits.md](pricing-and-limits.md).

## In this section

- [Capabilities](capabilities.md) — documented capabilities and how to delegate well
- [Channels and integrations](channels-and-integrations.md) — where it lives and what it connects to
- [Pricing and limits](pricing-and-limits.md) — published prices on 2026-12-30 and documented limits
- [Getting started](getting-started.md) — a safe first-week plan
- [Prompts](prompts.md) — original ready-to-copy prompts for rabbit OS3
- [Templates](templates.md) — original delegation and review templates
- [Checklists](checklists.md) — original checklists before, during and after delegation
- [Safety and privacy](safety-and-privacy.md) — trust boundary, approvals and data hygiene
- [Sources](sources.md) — official links and sources checked

| [health-and-wellbeing](health-and-wellbeing/README.md) | 10 |
| [home-and-family](home-and-family/README.md) | 10 |
| [shopping-and-errands](shopping-and-errands/README.md) | 10 |
| [social-and-community](social-and-community/README.md) | 10 |

## Official links

- [Homepage/r1](https://m.rabbit.tech/)
- [OS3 pricing support](https://m.rabbit.tech/support/article/os3-pricing)
- [Updates](https://m.rabbit.tech/updates)

<!-- expanded-library:start -->
## Expanded library

Beyond the ten overview pages above, this section holds 497 original items specific to rabbit OS3: connected-computer safety, teachable tasks and skills, hardware-plus-cloud boundaries, model and cost control, phone-call delegation and r1 creation. Counts below were measured from the files in this directory.

| Category | Items |
|---|---:|
| [Skills](skills/README.md) | 80 |
| [Prompts](prompts/README.md) | 60 |
| [Templates](templates/README.md) | 60 |
| [Scripts](scripts/README.md) | 20 |
| [Bundles](bundles/README.md) | 10 |
| [Examples](examples/README.md) | 26 |
| [Checklists](checklists/README.md) | 26 |
| [Glossaries](glossaries/README.md) | 8 |
| [Decision trees](decision-trees/README.md) | 8 |
| [Rubrics](rubrics/README.md) | 8 |
| [Playbooks](playbooks/README.md) | 18 |
| [Case studies](case-studies/README.md) | 6 |
| [Comparisons](comparisons/README.md) | 6 |
| [Troubleshooting](troubleshooting/README.md) | 18 |
| [Message packs](message-packs/README.md) | 6 |
| [Study plans](study-plans/README.md) | 5 |
| [Interview kits](interview-kits/README.md) | 5 |
| [Worksheets](worksheets/README.md) | 8 |
| **Total** | **497** |
<!-- expanded-library:end -->

## Expansion library (added 2026-12-25)

215 further original items were added for rabbit OS3: 119 items in twelve new categories (each with its own index), plus 96 items expanding existing categories (skills +20 to 80, prompts +20 to 60, templates +20 to 60, examples +10 to 26, checklists +10 to 26, playbooks +8 to 18, troubleshooting +8 to 18). Every expansion item states when to use it, inputs, steps, an approval gate, evidence of done, and limits with NOT VERIFIED marks. Section totals after expansion: **497 library items**, 30 category index pages, 10 overview pages, **625 files**. Counts were measured from the files on disk.

| New category | Items | Index |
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

## v14.0.0 expansion (2026-12-26)

44 new files: four new categories — [benchmarks](benchmarks/README.md),
[governance](governance/README.md), [onboarding](onboarding/README.md) and
[support](support/README.md) — 10 items each plus indexes, written for
rabbit OS3's documented shape and tied to its existing skills.

All 66 categories in this reference, including the v20.0.0 additions [search-and-retrieval](search-and-retrieval/README.md), [task-and-goal-management](task-and-goal-management/README.md), [email-and-inbox-workflows](email-and-inbox-workflows/README.md) and [writing-and-creativity](writing-and-creativity/README.md), are indexed in their own folders.

After later daily expansions this section has since grown to 889 files (measured 2027-01-01); totals quoted above are the dated expansion snapshot.
