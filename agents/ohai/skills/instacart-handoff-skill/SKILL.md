---
name: ohai-instacart-handoff-skill
description: Instacart handoff discipline with Ohai. Use when the deliverable is a grocery list handed to Instacart with substitutions bounded and the approval gate must stay human.
---

# Instacart handoff discipline (Ohai)

[Ohai overview](../../README.md) | [All Ohai skills](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Ohai or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../../sources.md).

## When to use

Use as a repeatable operating skill whenever Instacart handoff lands on you and the deliverable is a grocery list handed to Instacart with substitutions bounded.

Grounding: Ohai is a household/family assistant (assistant named O) for the adult coordinating a household: connect Google, Apple or Outlook calendars, send or forward texts, email, screenshots, PDFs and photos to extract events, tasks, reminders and notes, process school and sports updates, get a daily morning summary, share a household Circle with assigned to-dos and lists, plan meals with grocery lists and an Instacart connection, and use AI search/planning for options, hours, directions and trip checklists. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: the Instacart connection
- Deliverable: a grocery list handed to Instacart with substitutions bounded
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: substitution rules and a spend ceiling set before ordering

## Steps

1. State the outcome in one sentence: a grocery list handed to Instacart with substitutions bounded, from the Instacart connection, by a named date with time zone.
2. Give constraints up front: budget ceiling, who may be contacted, and what must never happen without approval.
3. Require the proposal before the action, then verify substitution rules and a spend ceiling set before ordering.
4. Approve the exact action only; treat expensive substitutions approved by default as the named failure this skill exists to prevent.
5. Close the loop: confirmation filed outside the chat, one rule tightened, next run scheduled or deliberately not.

## Approval gate

Stop and get an explicit human yes before anything is shared with the Circle, assigned to another person, added to a shared calendar, or sent to Instacart. For Instacart handoff specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is expensive substitutions approved by default. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Substitution rules and a spend ceiling set before ordering.
- The deliverable itself (a grocery list handed to Instacart with substitutions bounded) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Shared household calendars and family task coordination are Premium features, and pricing scales by number of people.
- Exact free-tier limits and trial length are unpublished on fetched pages.
- Direct inbox scanning scope beyond forwarding/upload is NOT VERIFIED
- Pricing context: Free $0 (reminders, meal planning and lists described as core; exact limits unpublished); Individual Premium $9.99/month; Premium Plus (Duo) $19.99/month; Premium Group $29.99/month; free trial length and annual pricing not stated on fetched pages; secondary reports note higher US App Store in-app prices (snapshot 2026-12-25). Confirm current prices and entitlements in official sources; see [pricing and limits](../../pricing-and-limits.md).

## Worked example

Scenario: a weekly shop with a EUR 42 ceiling, two items that must be the exact brand, and a list Sam edited twice. The job is a grocery list handed to Instacart with substitutions bounded. Hand Ohai the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- Source: the Instacart connection, opened and checked before the request is sent
- Plus, stated up front: the final list version, acceptable substitutions, and the hard spend ceiling including fees.

Request: "A grocery list handed to Instacart with substitutions bounded. Constraints: the final list version, acceptable substitutions, and the hard spend ceiling including fees. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: Substitution rules and a spend ceiling set before ordering, produced for the Tuesday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — expensive substitutions approved by default.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **Substitutions quietly replace allergy-safe or exact-brand items with lookalikes.** Recovery: mark no-substitute items explicitly and review the substitution list before checkout.
- **The basket total is under ceiling but delivery and service fees push it over.** Recovery: judge the order on the final charged total, fees included, before approving.
- **An old list version is ordered, duplicating what is already at home.** Recovery: pin the list by its last-edited time and confirm the agent is reading that version.

## Verification checklist

- [ ] The evidence this skill promises actually exists: substitution rules and a spend ceiling set before ordering.
- [ ] The middle step was really done, not skipped: "require the proposal before the action, then verify substitution rules and a spend ceiling set before ordering".
- [ ] The ordered list is the final version you approved.
- [ ] No-substitute items were not substituted.
- [ ] The charged total, fees included, is within ceiling.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Checkout is a payment: the final total and recipient store are approved by you, every time.
- Saved payment methods are used only within the ceiling you set for this order.
- Household consumption details are not shared beyond what the order itself requires.
- Ohai-specific boundary: anything placed in the shared Circle is visible to its members, so decide audience before content, especially for children's details. Shared calendars and family task coordination are Premium features, and booking appointments or paying bills are NOT VERIFIED as current capabilities — this skill treats them as reminders and preparation, with the transaction done by a human (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

This skill sits on documented Ohai capability: meal suggestions, grocery lists and the Instacart connection (see [capabilities](../../capabilities.md)). The safety rules above follow [Ohai safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Ohai sources.
## Related

- [Ohai overview](../../README.md)
- [Capabilities](../../capabilities.md)
- [Channels and integrations](../../channels-and-integrations.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Sources](../../sources.md)
