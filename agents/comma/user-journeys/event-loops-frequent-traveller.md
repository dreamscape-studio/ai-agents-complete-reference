# Event-Watching Loops User Journeys: Frequent Traveller

[Comma overview](../README.md) | [User Journeys index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for frequent traveller work centred on event-watching loops. Documented basis: Loops watch for events and message only on change. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- The exact event that counts as a change
- Check cadence and quiet hours
- Expiry date or maximum number of alerts
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Journey
1. Arrival: the frequent traveller starts with one concrete job, not a feature tour.
2. First win: Write the Loop spec with trigger, quiet rule and stop condition
3. Trust test: the first consequential step pauses for review instead of executing.
4. Habit: Test it against a known non-change to prove it stays silent
5. Strain point: A Loop that messages on every non-change and trains you to ignore it.
6. Exit or renewal: evidence reviewed, access kept, narrowed or revoked deliberately.

## Moments that decide trust
The first error message, the first bill or usage report, and the first time it says it cannot do something. Judge Comma on those three moments, not on the demo path.

## Approval gate
Loops prepare and alert; the action after an alert still waits at needs-review. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Alert history showing change-only messages with timestamps and source links. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A Loop that messages on every non-change and trains you to ignore it.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
