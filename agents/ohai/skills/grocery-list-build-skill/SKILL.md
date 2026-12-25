---
name: ohai-grocery-list-build-skill
description: Grocery list build discipline with Ohai. Use when the deliverable is a grocery list derived from the meal plan minus pantry stock and the approval gate must stay human.
---

# Grocery list build discipline (Ohai)

[Ohai overview](../../README.md) | [All Ohai skills](../../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Ohai or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../../sources.md).

## When to use

Use as a repeatable operating skill whenever grocery list build lands on you and the deliverable is a grocery list derived from the meal plan minus pantry stock.

Grounding: Ohai is a household/family assistant (assistant named O) for the adult coordinating a household: connect Google, Apple or Outlook calendars, send or forward texts, email, screenshots, PDFs and photos to extract events, tasks, reminders and notes, process school and sports updates, get a daily morning summary, share a household Circle with assigned to-dos and lists, plan meals with grocery lists and an Instacart connection, and use AI search/planning for options, hours, directions and trip checklists. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: meal plan plus household lists
- Deliverable: a grocery list derived from the meal plan minus pantry stock
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: pantry check recorded before the list is final

## Steps

1. State the outcome in one sentence: a grocery list derived from the meal plan minus pantry stock, from meal plan plus household lists, by a named date with time zone.
2. Give constraints up front: budget ceiling, who may be contacted, and what must never happen without approval.
3. Require the proposal before the action, then verify pantry check recorded before the list is final.
4. Approve the exact action only; treat buying duplicates of staples already at home as the named failure this skill exists to prevent.
5. Close the loop: confirmation filed outside the chat, one rule tightened, next run scheduled or deliberately not.

## Approval gate

Stop and get an explicit human yes before anything is shared with the Circle, assigned to another person, added to a shared calendar, or sent to Instacart. For grocery list build specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is buying duplicates of staples already at home. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Pantry check recorded before the list is final.
- The deliverable itself (a grocery list derived from the meal plan minus pantry stock) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Booking appointments, paying bills or other external transactions are NOT VERIFIED as current capabilities, so payment stays human.
- Shared household calendars and family task coordination are Premium features, and pricing scales by number of people.
- Web as a full product surface is NOT VERIFIED
- Pricing context: Free $0 (reminders, meal planning and lists described as core; exact limits unpublished); Individual Premium $9.99/month; Premium Plus (Duo) $19.99/month; Premium Group $29.99/month; free trial length and annual pricing not stated on fetched pages; secondary reports note higher US App Store in-app prices (snapshot 2026-12-25). Confirm current prices and entitlements in official sources; see [pricing and limits](../../pricing-and-limits.md).

## Worked example

Scenario: a Tuesday dinner for six where one child has a nut allergy and one adult avoids dairy, cooked from what is already in the pantry. The job is a grocery list derived from the meal plan minus pantry stock. Hand Ohai the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- Source: meal plan plus household lists, opened and checked before the request is sent
- Plus, stated up front: the allergy list exactly as the person states it, what is already at home, and the time cooking can start.

Request: "A grocery list derived from the meal plan minus pantry stock. Constraints: the allergy list exactly as the person states it, what is already at home, and the time cooking can start. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: Pantry check recorded before the list is final, produced for the Tuesday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — buying duplicates of staples already at home.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **A sauce, stock or marinade hides the allergen the headline ingredients avoided.** Recovery: check labels of every prepared ingredient, not just fresh ones, and swap the item rather than risking 'probably fine'.
- **The plan is nutritionally fine but impossible in the time or equipment available.** Recovery: state the hard time limit up front and require the plan to show start-to-table timing.
- **Leftovers are planned into a second meal past their safe storage window.** Recovery: date leftovers when cooked and drop any reuse that crosses the safe window.

## Verification checklist

- [ ] The evidence this skill promises actually exists: pantry check recorded before the list is final.
- [ ] The middle step was really done, not skipped: "require the proposal before the action, then verify pantry check recorded before the list is final".
- [ ] Every dish and sauce was checked against the allergy list, labels included.
- [ ] Cross-contact steps (boards, utensils, serving spoons) are named.
- [ ] The plan fits the stated time, budget and equipment.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Allergy decisions are never guessed: when a label or ingredient is uncertain, ask the person or leave it out.
- Health details shared for meal planning stay inside the household and are not pasted into external services.
- This skill plans food; it does not diagnose, and symptoms or medication questions go to a clinician.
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
