# Automating schedule conflict surfacing with a silence rule (Ohai)

[Ohai overview](../README.md) | [All Ohai automations](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Ohai or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use when schedule conflict surfacing should happen on a trigger without you remembering, but only while a silence rule stops it becoming noise.

Grounding: Ohai is a household/family assistant (assistant named O) for the adult coordinating a household: connect Google, Apple or Outlook calendars, send or forward texts, email, screenshots, PDFs and photos to extract events, tasks, reminders and notes, process school and sports updates, get a daily morning summary, share a household Circle with assigned to-dos and lists, plan meals with grocery lists and an Instacart connection, and use AI search/planning for options, hours, directions and trip checklists. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: synced household calendars
- Deliverable: clashes between family members' events flagged early
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: conflicts reported with enough lead time to swap duties

## Steps

1. Write the trigger in one sentence: what event in synced household calendars starts schedule conflict surfacing, and what must never trigger it.
2. Define the output as clashes between family members' events flagged early, plus a silence rule: no message when nothing changed.
3. Add a stop condition and an expiry or review date before switching it on.
4. Observe one full cycle including a no-news period; verify conflicts reported with enough lead time to swap duties.
5. If it fires wrongly or risks a clash found on the morning it happens, pause it first and diagnose second.

## Approval gate

Stop and get an explicit human yes before anything is shared with the Circle, assigned to another person, added to a shared calendar, or sent to Instacart. For schedule conflict surfacing specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is a clash found on the morning it happens. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Conflicts reported with enough lead time to swap duties.
- The deliverable itself (clashes between family members' events flagged early) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Booking appointments, paying bills or other external transactions are NOT VERIFIED as current capabilities, so payment stays human.
- Shared household calendars and family task coordination are Premium features, and pricing scales by number of people.
- Direct inbox scanning scope beyond forwarding/upload is NOT VERIFIED
- Pricing context: Free $0 (reminders, meal planning and lists described as core; exact limits unpublished); Individual Premium $9.99/month; Premium Plus (Duo) $19.99/month; Premium Group $29.99/month; free trial length and annual pricing not stated on fetched pages; secondary reports note higher US App Store in-app prices (snapshot 2026-12-25). Confirm current prices and entitlements in official sources; see [pricing and limits](../pricing-and-limits.md).

## Related

- [Ohai overview](../README.md)
- [Capabilities](../capabilities.md)
- [Channels and integrations](../channels-and-integrations.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Sources](../sources.md)
