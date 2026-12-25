# Troubleshooting: Instacart handoff went wrong (Ohai)

[Ohai overview](../README.md) | [All Ohai troubleshooting](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence; not affiliated with Ohai or its maker. Documented capabilities are vendor claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. See [sources](../sources.md).

## When to use

Use when Instacart handoff produced the wrong result, nothing at all, or a result you cannot verify, and you need a grocery list handed to Instacart with substitutions bounded anyway.

Grounding: Ohai is a household/family assistant (assistant named O) for the adult coordinating a household: connect Google, Apple or Outlook calendars, send or forward texts, email, screenshots, PDFs and photos to extract events, tasks, reminders and notes, process school and sports updates, get a daily morning summary, share a household Circle with assigned to-dos and lists, plan meals with grocery lists and an Instacart connection, and use AI search/planning for options, hours, directions and trip checklists. This page stays inside those documented surfaces; anything beyond them is NOT VERIFIED here and must be confirmed in official sources before use.

## Inputs

- Source: the Instacart connection
- Deliverable: a grocery list handed to Instacart with substitutions bounded
- Constraints stated up front: date window with time zone, budget or approval ceiling, who may be contacted or changed, and what must never happen without approval
- Evidence target agreed before starting: substitution rules and a spend ceiling set before ordering

## Steps

1. Reproduce small: one item from the Instacart connection, read-only, and compare the result with a grocery list handed to Instacart with substitutions bounded.
2. Separate the fault: wrong source, wrong scope, stale sync, plan limit, ambiguous instruction, or product error.
3. Check the usual culprit first: expensive substitutions approved by default.
4. Fix one variable, retest, and verify substitution rules and a spend ceiling set before ordering before resuming at full volume.
5. If it cannot be verified, treat the task as not done, keep the manual fallback, and record the fault for support.

## Approval gate

Stop and get an explicit human yes before anything is shared with the Circle, assigned to another person, added to a shared calendar, or sent to Instacart. For Instacart handoff specifically, the approval must show the exact recipient, amount, date and wording involved, because the failure this gate prevents is expensive substitutions approved by default. A vague earlier instruction is not approval for a specific action.

## Evidence of completion

- Substitution rules and a spend ceiling set before ordering.
- The deliverable itself (a grocery list handed to Instacart with substitutions bounded) is visible and matches the approved proposal.
- Confirmation, receipt or log entry is kept outside the chat or product, so cancellation or closure cannot erase it.
- Anything that could not be confirmed is recorded as NOT VERIFIED, not smoothed over.

## Limits and NOT VERIFIED

- Exact free-tier limits and trial length are unpublished on fetched pages.
- Booking appointments, paying bills or other external transactions are NOT VERIFIED as current capabilities, so payment stays human.
- Independent security audit is NOT VERIFIED
- Pricing context: Free $0 (reminders, meal planning and lists described as core; exact limits unpublished); Individual Premium $9.99/month; Premium Plus (Duo) $19.99/month; Premium Group $29.99/month; free trial length and annual pricing not stated on fetched pages; secondary reports note higher US App Store in-app prices (snapshot 2026-12-25). Confirm current prices and entitlements in official sources; see [pricing and limits](../pricing-and-limits.md).

## Related

- [Ohai overview](../README.md)
- [Capabilities](../capabilities.md)
- [Channels and integrations](../channels-and-integrations.md)
- [Pricing and limits](../pricing-and-limits.md)
- [Safety and privacy](../safety-and-privacy.md)
- [Sources](../sources.md)
