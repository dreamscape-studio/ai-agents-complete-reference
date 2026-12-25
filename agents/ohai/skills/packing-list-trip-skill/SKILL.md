---
name: ohai-packing-list-trip-skill
description: Packing list for a trip discipline with Ohai. Use when the deliverable is a packing list per person with shared items owned once and the approval gate must stay human.
---

# Packing list for a trip discipline (Ohai)

[Ohai overview](../../README.md) | [All Ohai skills](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Ohai or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../../sources.md).

## When to use

Use as a repeatable operating skill whenever packing list for a trip lands on you and the deliverable is a packing list per person with shared items owned once.

Grounding: Ohai is a household/family assistant (assistant named O) for the adult coordinating a household: connect Google, Apple or Outlook calendars, send or forward texts, email, screenshots, PDFs and photos to extract events, tasks, reminders and notes, process school and sports updates, get a daily morning summary, share a household Circle with assigned to-dos and lists, plan meals with grocery lists and an Instacart connection, and use AI search/planning for options, hours, directions and trip checklists. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: trip dates and traveller list
- Deliverable: a packing list per person with shared items owned once
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: shared items have exactly one named owner

## Steps

1. State the outcome in one sentence: a packing list per person with shared items owned once, from trip dates and traveller list, by a named date with time zone.
2. Give constraints up front: budget ceiling, who may be contacted, and what must never happen without approval.
3. Require the proposal before the action, then verify shared items have exactly one named owner.
4. Approve the exact action only; treat everyone packing the charger, nobody packing medication as the named failure this skill exists to prevent.
5. Close the loop: confirmation filed outside the chat, one rule tightened, next run scheduled or deliberately not.

## Approval gate

Stop and get an explicit human yes before anything is shared with the Circle, assigned to another person, added to a shared calendar, or sent to Instacart. For packing list for a trip specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is everyone packing the charger, nobody packing medication. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Shared items have exactly one named owner.
- The deliverable itself (a packing list per person with shared items owned once) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Shared household calendars and family task coordination are Premium features, and pricing scales by number of people.
- Exact free-tier limits and trial length are unpublished on fetched pages.
- Annual discount and exact trial length are NOT VERIFIED
- Pricing context: Free $0 (reminders, meal planning and lists described as core; exact limits unpublished); Individual Premium $9.99/month; Premium Plus (Duo) $19.99/month; Premium Group $29.99/month; free trial length and annual pricing not stated on fetched pages; secondary reports note higher US App Store in-app prices (snapshot 2026-12-25). Confirm current prices and entitlements in official sources; see [pricing and limits](../../pricing-and-limits.md).

## Worked example

Scenario: a Tuesday outing for four people, a USD 64 ceiling, and one guest who cannot arrive before 11:20. The job is a packing list per person with shared items owned once. Hand Ohai the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- Source: trip dates and traveller list, opened and checked before the request is sent
- Plus, stated up front: party size, arrival window, dietary or access needs, and the cancellation terms you will accept.

Request: "A packing list per person with shared items owned once. Constraints: party size, arrival window, dietary or access needs, and the cancellation terms you will accept. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: Shared items have exactly one named owner, produced for the Tuesday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — everyone packing the charger, nobody packing medication.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The option chosen fits the headline price but not the total once fees, taxes or a minimum spend are added.** Recovery: require the all-in total before approval and reject any option quoted without it.
- **Times are quoted in the venue's or another city's time zone, so the plan is an hour wrong on the day.** Recovery: restate every time with its time zone and convert once, in writing, before confirming.
- **A booking is 'confirmed' in chat but no confirmation code or email exists.** Recovery: treat it as unbooked until the confirmation artefact is in your hands; rebook or fall back to the named alternative.

## Verification checklist

- [ ] The evidence this skill promises actually exists: shared items have exactly one named owner.
- [ ] The middle step was really done, not skipped: "require the proposal before the action, then verify shared items have exactly one named owner".
- [ ] The all-in total, including fees, is at or under the stated ceiling.
- [ ] Date, start time and time zone match what the group agreed.
- [ ] A confirmation code or email exists outside the chat.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- No non-refundable booking is approved from a summary alone; cancellation terms must be visible first.
- Guest details (names, phone numbers, dietary or medical notes) are shared with a venue only as far as the booking requires.
- A plan that depends on one person's arrival keeps a named fallback, so a delay does not strand the group.
- Ohai-specific boundary: anything placed in the shared Circle is visible to its members, so decide audience before content, especially for children's details. Shared calendars and family task coordination are Premium features, and booking appointments or paying bills are NOT VERIFIED as current capabilities — this skill treats them as reminders and preparation, with the transaction done by a human (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

This skill sits on documented Ohai capability: shared household calendars, assigned to-dos, shared reminders and prep/packing lists (Premium); and AI search/planning for options, recommendations, hours, directions and trip checklists (see [capabilities](../../capabilities.md)). The safety rules above follow [Ohai safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Ohai sources.
## Related

- [Ohai overview](../../README.md)
- [Capabilities](../../capabilities.md)
- [Channels and integrations](../../channels-and-integrations.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Sources](../../sources.md)
