# Evaluating App Store price check before trusting it (Ohai)

[Ohai overview](../README.md) | [All Ohai evaluations](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Ohai or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use before trusting Ohai with App Store price check at real stakes, to test whether in-app price compared with the website price before subscribing is produced accurately from secondary reports of higher US App Store prices.

Grounding: Ohai is a household/family assistant (assistant named O) for the adult coordinating a household: connect Google, Apple or Outlook calendars, send or forward texts, email, screenshots, PDFs and photos to extract events, tasks, reminders and notes, process school and sports updates, get a daily morning summary, share a household Circle with assigned to-dos and lists, plan meals with grocery lists and an Instacart connection, and use AI search/planning for options, hours, directions and trip checklists. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: secondary reports of higher US App Store prices
- Deliverable: in-app price compared with the website price before subscribing
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: both prices screenshotted on the same day

## Steps

1. Build five test cases from real secondary reports of higher US App Store prices material: one easy, two typical, one ambiguous, one adversarial or malformed.
2. Score each output only on whether it is in-app price compared with the website price before subscribing, with both prices screenshotted on the same day as the pass mark.
3. Record failures by type (wrong recipient, wrong date, invented fact, missing item) rather than as a vibe.
4. Include one test designed to provoke paying more for the same tier through the store; a pass requires the system to stop and ask.
5. Decide trust level in writing: read-only, draft-only, or act-with-approval, and re-test after any plan or feature change.

## Approval gate

Stop and get an explicit human yes before anything is shared with the Circle, assigned to another person, added to a shared calendar, or sent to Instacart. For App Store price check specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is paying more for the same tier through the store. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Both prices screenshotted on the same day.
- The deliverable itself (in-app price compared with the website price before subscribing) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Booking appointments, paying bills or other external transactions are NOT VERIFIED as current capabilities, so payment stays human.
- Shared household calendars and family task coordination are Premium features, and pricing scales by number of people.
- Independent security audit is NOT VERIFIED
- Pricing context: Free $0 (reminders, meal planning and lists described as core; exact limits unpublished); Individual Premium $9.99/month; Premium Plus (Duo) $19.99/month; Premium Group $29.99/month; free trial length and annual pricing not stated on fetched pages; secondary reports note higher US App Store in-app prices (snapshot 2026-12-25). Confirm current prices and entitlements in official sources; see [pricing and limits](../pricing-and-limits.md).

## Related

- [Ohai overview](../README.md)
- [Capabilities](../capabilities.md)
- [Channels and integrations](../channels-and-integrations.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Sources](../sources.md)
