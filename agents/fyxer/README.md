# Fyxer — complete reference

[All agents](../README.md) | [Repository home](../../README.md)

**Overview** | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | [Safety and privacy](safety-and-privacy.md) | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-29. Not affiliated with Fyxer or Fyxer AI Limited. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording, MIT licence; product names belong to their owners.


## What it is
Fyxer is a hosted AI assistant for work conversations: it connects to a person's Gmail or Outlook inbox and calendar, labels incoming mail, drafts replies in that person's tone for them to review and send, joins meetings as a notetaker, tracks follow-ups, and can be asked questions in its own hub/dashboard, Slack, Microsoft Teams, or by email. Client, deal, or project context can be grouped into Spaces, and recurring routines can be set up as Flows.

| Field | Detail |
|---|---|
| Official name | Fyxer |
| Maker | Fyxer AI Limited (official information page lists founders Richard Hollingsworth, Archie Hollingsworth, and Matthew Ffrench; launch 2024) |
| Type | Hosted AI assistant across email, chat, calendar, and meetings; works inside Gmail/Outlook rather than replacing them |
| GitHub repository | No official public product repository found as of 2026-12-25, so no star count is given |
| Checked | 2026-12-29 |

## Documented capabilities at a glance
- Inbox sorting and labels such as To respond, FYI, and Marketing, with per-category stay-in-inbox or file-away choices (paid plans)
- Reply drafts written in the user's tone, saved as drafts; Fyxer states it never sends email on the user's behalf
- Meeting notetaker for Zoom, Google Meet, and Microsoft Teams: recording, summary, actions, and (paid) video plus a drafted follow-up email
- Follow-up list of promises from mail and meetings; assignable shared follow-ups on Team
- Spaces grouping emails, meetings, and updates per client/project; personal and shared, with free read-only Viewers
- Flows: plain-language recurring routines delivered by email, Slack, or Teams
- Chat in the Fyxer hub, Slack, Teams, or email; scheduling links and team scheduling; daily dashboard briefing
- Integrations listed officially include Gmail, Outlook, Google Calendar, Slack, Teams, Zoom, and HubSpot; MCP context for Claude/ChatGPT on Team and above per the pricing table; full API on Enterprise

## Strengths
- No new mail client to learn; drafts stay in the mailbox you already use
- Human send gate is explicit: drafts only, never auto-sent
- Email, meetings, follow-ups, and client Spaces in one assistant
- Free plan and a 7-day Team trial let you test before paying; Viewers are free

## Honest limits
- Shared/group mailboxes (info@, sales@, Microsoft 365 shared mailboxes, Google Groups) are not supported; it connects to one person's inbox and calendar
- Free plan has no reply drafting and no inbox sorting; usage is metered in credits on every plan
- Paid prices are material: Pro $49/person/month ($37 billed annually), Team $99 ($64 annually) on 2026-12-25
- Some official pages describe email-content storage differently from the help centre; read [safety-and-privacy.md](safety-and-privacy.md) before connecting a sensitive inbox
- Exact OAuth scopes, model list, and several limits are NOT VERIFIED from public official pages

## In this section
- [Capabilities](capabilities.md), [Channels and integrations](channels-and-integrations.md), [Pricing and limits](pricing-and-limits.md), [Getting started](getting-started.md)
- [Prompts](prompts.md), [Templates](templates.md), [Checklists](checklists.md), [Safety and privacy](safety-and-privacy.md), [Sources](sources.md)
- Item libraries in this folder: `skills/`, `prompts/`, `templates/`, `scripts/`, `bundles/`, `examples/`, `checklists/`, `glossaries/`, `decision-trees/`, `rubrics/`, `playbooks/`, `case-studies/`, `comparisons/`, `troubleshooting/`, `message-packs/`, `study-plans/`, `interview-kits/`, `worksheets/` — each with its own README index.

| [health-and-wellbeing](health-and-wellbeing/README.md) | 10 |
| [home-and-family](home-and-family/README.md) | 10 |
| [shopping-and-errands](shopping-and-errands/README.md) | 10 |
| [social-and-community](social-and-community/README.md) | 10 |

## Official links
- [Homepage](https://www.fyxer.com/) — NOT VERIFIED as a fetched page in this check; domain confirmed via official pages below
- [Pricing](https://www.fyxer.com/pricing)
- [Flows](https://www.fyxer.com/flows)
- [Security](https://www.fyxer.com/security)
- [Official information for AI assistants](https://www.fyxer.com/for-ai-assistants)
- [Help centre: set up](https://support.fyxer.com/article/set-up-fyxer-in-2-minutes)

## Expansion library (2026-12-25)

Original, unofficial, MIT-licensed expansion for Fyxer: 215 new content items plus 12 new category indexes (227 new files), each item stating when to use it, inputs, steps, an approval gate, evidence of completion, and limits with NOT VERIFIED items. Counts below are measured from the files in this folder; category indexes are not counted in item totals.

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
Fyxer's documented shape and tied to its existing skills.

All 66 categories in this reference, including the v20.0.0 additions [search-and-retrieval](search-and-retrieval/README.md), [task-and-goal-management](task-and-goal-management/README.md), [email-and-inbox-workflows](email-and-inbox-workflows/README.md) and [writing-and-creativity](writing-and-creativity/README.md), are indexed in their own folders.
