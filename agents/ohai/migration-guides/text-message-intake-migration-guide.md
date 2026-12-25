# Migrating to Ohai for text message intake

[Ohai overview](../README.md) | [All Ohai migration guides](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Ohai or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use when moving text message intake into Ohai from a manual habit or another tool, without losing history or silently widening access.

Grounding: Ohai is a household/family assistant (assistant named O) for the adult coordinating a household: connect Google, Apple or Outlook calendars, send or forward texts, email, screenshots, PDFs and photos to extract events, tasks, reminders and notes, process school and sports updates, get a daily morning summary, share a household Circle with assigned to-dos and lists, plan meals with grocery lists and an Instacart connection, and use AI search/planning for options, hours, directions and trip checklists. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: text messaging surface
- Deliverable: household information sent by text converted into list items
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: converted item confirmed with the sender

## Steps

1. Inventory the current state of text message intake: where text messaging surface lives, who depends on it, and what history must survive.
2. Export or copy household information sent by text converted into list items into a plain, dated format you control before changing anything.
3. Map each old step to its new home; name the steps with no equivalent instead of pretending parity.
4. Run old and new in parallel for one real cycle and verify converted item confirmed with the sender in the new route.
5. Cut over on a chosen date, revoke the old access at the provider, and watch for a text meant for a person being treated as an instruction in the first week.

## Approval gate

Stop and get an explicit human yes before anything is shared with the Circle, assigned to another person, added to a shared calendar, or sent to Instacart. For text message intake specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is a text meant for a person being treated as an instruction. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Converted item confirmed with the sender.
- The deliverable itself (household information sent by text converted into list items) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Shared household calendars and family task coordination are Premium features, and pricing scales by number of people.
- Exact free-tier limits and trial length are unpublished on fetched pages.
- Annual discount and exact trial length are NOT VERIFIED
- Pricing context: Free $0 (reminders, meal planning and lists described as core; exact limits unpublished); Individual Premium $9.99/month; Premium Plus (Duo) $19.99/month; Premium Group $29.99/month; free trial length and annual pricing not stated on fetched pages; secondary reports note higher US App Store in-app prices (snapshot 2026-12-25). Confirm current prices and entitlements in official sources; see [pricing and limits](../pricing-and-limits.md).

## Related

- [Ohai overview](../README.md)
- [Capabilities](../capabilities.md)
- [Channels and integrations](../channels-and-integrations.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Sources](../sources.md)
