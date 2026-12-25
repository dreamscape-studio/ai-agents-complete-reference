# Example: Event-Watching Loops With A Two-person Handoff

[Comma overview](../README.md) | [Examples index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for a two-person handoff work centred on event-watching loops. Documented basis: Loops watch for events and message only on change. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- The exact event that counts as a change
- Check cadence and quiet hours
- Expiry date or maximum number of alerts
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Scenario
An illustrative case of a two-person handoff involving event-watching loops. Original scenario written for this reference; not a transcript and not a performance claim.

## You ask
> Write the Loop spec with trigger, quiet rule and stop condition Deadline and ceiling are stated; pause before anything consequential.

## What should come back
Test it against a known non-change to prove it stays silent Unknowns are labelled, totals are shown, and the next decision is yours.

## You verify
Alert history showing change-only messages with timestamps and source links.

## Lesson
The win is not speed; it is that the risky step waited for you and the evidence survived outside the chat.

## Approval gate
Loops prepare and alert; the action after an alert still waits at needs-review. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A Loop that messages on every non-change and trains you to ignore it.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
