# Migrating to Ohai for App Store price check

[Ohai overview](../README.md) | [All Ohai migration guides](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Ohai or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use when moving App Store price check into Ohai from a manual habit or another tool, without losing history or silently widening access.

Grounding: Ohai is a household/family assistant (assistant named O) for the adult coordinating a household: connect Google, Apple or Outlook calendars, send or forward texts, email, screenshots, PDFs and photos to extract events, tasks, reminders and notes, process school and sports updates, get a daily morning summary, share a household Circle with assigned to-dos and lists, plan meals with grocery lists and an Instacart connection, and use AI search/planning for options, hours, directions and trip checklists. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: secondary reports of higher US App Store prices
- Deliverable: in-app price compared with the website price before subscribing
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: both prices screenshotted on the same day

## Steps

1. Inventory the current state of App Store price check: where secondary reports of higher US App Store prices lives, who depends on it, and what history must survive.
2. Export or copy in-app price compared with the website price before subscribing into a plain, dated format you control before changing anything.
3. Map each old step to its new home; name the steps with no equivalent instead of pretending parity.
4. Run old and new in parallel for one real cycle and verify both prices screenshotted on the same day in the new route.
5. Cut over on a chosen date, revoke the old access at the provider, and watch for paying more for the same tier through the store in the first week.

## Approval gate

Stop and get an explicit human yes before anything is shared with the Circle, assigned to another person, added to a shared calendar, or sent to Instacart. For App Store price check specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is paying more for the same tier through the store. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Both prices screenshotted on the same day.
- The deliverable itself (in-app price compared with the website price before subscribing) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Exact free-tier limits and trial length are unpublished on fetched pages.
- Booking appointments, paying bills or other external transactions are NOT VERIFIED as current capabilities, so payment stays human.
- Web as a full product surface is NOT VERIFIED
- Pricing context: Free $0 (reminders, meal planning and lists described as core; exact limits unpublished); Individual Premium $9.99/month; Premium Plus (Duo) $19.99/month; Premium Group $29.99/month; free trial length and annual pricing not stated on fetched pages; secondary reports note higher US App Store in-app prices (snapshot 2026-12-25). Confirm current prices and entitlements in official sources; see [pricing and limits](../pricing-and-limits.md).

## Related

- [Ohai overview](../README.md)
- [Capabilities](../capabilities.md)
- [Channels and integrations](../channels-and-integrations.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Sources](../sources.md)
