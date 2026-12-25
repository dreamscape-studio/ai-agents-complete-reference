---
name: martin-research-options-brief-skill
description: Research options brief discipline with Martin. Use when the deliverable is a shortlist of options with prices, trade-offs and sources and the approval gate must stay human.
---

# Research options brief discipline (Martin)

[Martin overview](../../README.md) | [All Martin skills](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Martin or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../../sources.md).

## When to use

Use as a repeatable operating skill whenever research options brief lands on you and the deliverable is a shortlist of options with prices, trade-offs and sources.

Grounding: Martin is a single-user executive-assistant style agent reachable by phone call, SMS, WhatsApp, email, Slack, iOS app and web, with Gmail/Outlook inbox work, multi-account calendar work, to-dos, reminders, notes, research, contact texting/calling after phone-number connection and iOS contact sync, image analysis and PDF/TXT/CSV parsing; Pro adds wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts/triage. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: a research task delegated to Martin
- Deliverable: a shortlist of options with prices, trade-offs and sources
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: source link and check date beside every price

## Steps

1. State the outcome in one sentence: a shortlist of options with prices, trade-offs and sources, from a research task delegated to Martin, by a named date with time zone.
2. Give constraints up front: budget ceiling, who may be contacted, and what must never happen without approval.
3. Require the proposal before the action, then verify source link and check date beside every price.
4. Approve the exact action only; treat stale prices presented as current as the named failure this skill exists to prevent.
5. Close the loop: confirmation filed outside the chat, one rule tightened, next run scheduled or deliberately not.

## Approval gate

Stop and get an explicit human yes before Martin sends mail, texts or calls a contact, books or moves a calendar event, or applies labels/folders in bulk. For research options brief specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is stale prices presented as current. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Source link and check date beside every price.
- The deliverable itself (a shortlist of options with prices, trade-offs and sources) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Contact texting/calling requires phone-number connection and iOS contact sync; no Android app was found.
- Key background features (wake-up calls, digest, Cc-to-schedule, proactive drafts) are Pro features.
- Telegram scope beyond the app 1.5.100 release note is NOT VERIFIED
- Pricing context: Basic $21/month billed yearly or $35 monthly (basic models, limited proactive actions, 2 tasks at a time); Pro $30 yearly-billed or $49 monthly (most advanced models, unlimited proactive actions and custom tasks); 7-day trial, no permanent free plan (snapshot 2026-12-25). Confirm current prices and entitlements in official sources; see [pricing and limits](../../pricing-and-limits.md).

## Worked example

Scenario: choosing between three options before Monday, where the cheapest looks best until its limits are read closely. The job is a shortlist of options with prices, trade-offs and sources. Hand Martin the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- Source: a research task delegated to Martin, opened and checked before the request is sent
- Plus, stated up front: the decision criteria in priority order, the budget ceiling, and what would disqualify an option outright.

Request: "A shortlist of options with prices, trade-offs and sources. Constraints: the decision criteria in priority order, the budget ceiling, and what would disqualify an option outright. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: Source link and check date beside every price, produced for the Monday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — stale prices presented as current.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The shortlist repeats marketing claims as facts, with no source or date behind them.** Recovery: require a source and check date per claim; anything unsourced is labelled NOT VERIFIED in the brief.
- **Options are compared on different terms (one monthly, one yearly, one without fees).** Recovery: normalise every option to the same period and all-in cost before ranking.
- **The brief recommends confidently while the decisive fact (availability, eligibility, licence) was never checked.** Recovery: name the decisive fact, check it in the primary source, and only then accept a recommendation.

## Verification checklist

- [ ] The evidence this skill promises actually exists: source link and check date beside every price.
- [ ] The middle step was really done, not skipped: "require the proposal before the action, then verify source link and check date beside every price".
- [ ] Each load-bearing claim carries a source and date.
- [ ] All options are costed on identical terms.
- [ ] Unconfirmed points are marked NOT VERIFIED, not smoothed over.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Research reads public sources; it does not sign up, pay, or hand over personal details to 'check' an option.
- Sponsored or affiliate material is treated as advertising, not evidence.
- A recommendation that spends money still passes your approval gate like any other spend.
- Martin-specific boundary: contact texting/calling needs phone-number connection and iOS contact sync (no Android app was found), key background features are Pro-only, and continuity is NOT VERIFIED — secondary reporting says the founders pivoted in Jan 2026 while plans remained on sale, with no official status notice found. Keep your own copies of anything this skill produces so a pivot or shutdown cannot take it with it (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

This skill sits on documented Martin capability: research tasks (see [capabilities](../../capabilities.md)). The safety rules above follow [Martin safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Martin sources.
## Related

- [Martin overview](../../README.md)
- [Capabilities](../../capabilities.md)
- [Channels and integrations](../../channels-and-integrations.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Sources](../../sources.md)
