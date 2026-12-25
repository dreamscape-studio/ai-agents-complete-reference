---
name: ohai-ai-search-options-skill
description: AI search options discipline with Ohai. Use when the deliverable is options for an outing with hours, directions and prices and the approval gate must stay human.
---

# AI search options discipline (Ohai)

[Ohai overview](../../README.md) | [All Ohai skills](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Ohai or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../../sources.md).

## When to use

Use as a repeatable operating skill whenever AI search options lands on you and the deliverable is options for an outing with hours, directions and prices.

Grounding: Ohai is a household/family assistant (assistant named O) for the adult coordinating a household: connect Google, Apple or Outlook calendars, send or forward texts, email, screenshots, PDFs and photos to extract events, tasks, reminders and notes, process school and sports updates, get a daily morning summary, share a household Circle with assigned to-dos and lists, plan meals with grocery lists and an Instacart connection, and use AI search/planning for options, hours, directions and trip checklists. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: AI search/planning
- Deliverable: options for an outing with hours, directions and prices
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: hours checked against the venue's own page

## Steps

1. State the outcome in one sentence: options for an outing with hours, directions and prices, from AI search/planning, by a named date with time zone.
2. Give constraints up front: budget ceiling, who may be contacted, and what must never happen without approval.
3. Require the proposal before the action, then verify hours checked against the venue's own page.
4. Approve the exact action only; treat stale opening hours sending the family to a closed venue as the named failure this skill exists to prevent.
5. Close the loop: confirmation filed outside the chat, one rule tightened, next run scheduled or deliberately not.

## Approval gate

Stop and get an explicit human yes before anything is shared with the Circle, assigned to another person, added to a shared calendar, or sent to Instacart. For AI search options specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is stale opening hours sending the family to a closed venue. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Hours checked against the venue's own page.
- The deliverable itself (options for an outing with hours, directions and prices) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Booking appointments, paying bills or other external transactions are NOT VERIFIED as current capabilities, so payment stays human.
- Shared household calendars and family task coordination are Premium features, and pricing scales by number of people.
- Direct inbox scanning scope beyond forwarding/upload is NOT VERIFIED
- Pricing context: Free $0 (reminders, meal planning and lists described as core; exact limits unpublished); Individual Premium $9.99/month; Premium Plus (Duo) $19.99/month; Premium Group $29.99/month; free trial length and annual pricing not stated on fetched pages; secondary reports note higher US App Store in-app prices (snapshot 2026-12-25). Confirm current prices and entitlements in official sources; see [pricing and limits](../../pricing-and-limits.md).

## Worked example

Scenario: choosing between three options before Wednesday, where the cheapest looks best until its limits are read closely. The job is options for an outing with hours, directions and prices. Hand Ohai the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- Source: AI search/planning, opened and checked before the request is sent
- Plus, stated up front: the decision criteria in priority order, the budget ceiling, and what would disqualify an option outright.

Request: "Options for an outing with hours, directions and prices. Constraints: the decision criteria in priority order, the budget ceiling, and what would disqualify an option outright. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: Hours checked against the venue's own page, produced for the Wednesday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — stale opening hours sending the family to a closed venue.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The shortlist repeats marketing claims as facts, with no source or date behind them.** Recovery: require a source and check date per claim; anything unsourced is labelled NOT VERIFIED in the brief.
- **Options are compared on different terms (one monthly, one yearly, one without fees).** Recovery: normalise every option to the same period and all-in cost before ranking.
- **The brief recommends confidently while the decisive fact (availability, eligibility, licence) was never checked.** Recovery: name the decisive fact, check it in the primary source, and only then accept a recommendation.

## Verification checklist

- [ ] The evidence this skill promises actually exists: hours checked against the venue's own page.
- [ ] The middle step was really done, not skipped: "require the proposal before the action, then verify hours checked against the venue's own page".
- [ ] Each load-bearing claim carries a source and date.
- [ ] All options are costed on identical terms.
- [ ] Unconfirmed points are marked NOT VERIFIED, not smoothed over.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Research reads public sources; it does not sign up, pay, or hand over personal details to 'check' an option.
- Sponsored or affiliate material is treated as advertising, not evidence.
- A recommendation that spends money still passes your approval gate like any other spend.
- Ohai-specific boundary: anything placed in the shared Circle is visible to its members, so decide audience before content, especially for children's details. Shared calendars and family task coordination are Premium features, and booking appointments or paying bills are NOT VERIFIED as current capabilities — this skill treats them as reminders and preparation, with the transaction done by a human (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

This skill sits on documented Ohai capability: AI search/planning for options, recommendations, hours, directions and trip checklists (see [capabilities](../../capabilities.md)). The safety rules above follow [Ohai safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Ohai sources.
## Related

- [Ohai overview](../../README.md)
- [Capabilities](../../capabilities.md)
- [Channels and integrations](../../channels-and-integrations.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Sources](../../sources.md)
