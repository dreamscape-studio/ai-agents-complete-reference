# Event-Watching Loops Scorecard Template

[Comma overview](../README.md) | [Templates index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for scorecard work centred on event-watching loops. Documented basis: Loops watch for events and message only on change. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Template
| Field | Your entry |
|---|---|
| Purpose (scorecard) |  |
| Owner |  |
| Date and timezone |  |
| The exact event that counts as a change |  |
| Check cadence and quiet hours |  |
| Expiry date or maximum number of alerts |  |
| Ceiling |  |
| Approval gate |  |
| Evidence link or reference |  |
| Open questions / NOT VERIFIED |  |

## Field guidance
1. Write the Loop spec with trigger, quiet rule and stop condition
2. Test it against a known non-change to prove it stays silent
3. Review the first three alerts by hand before trusting silence

## Mini-example
A completed row names a real deadline, a numeric ceiling and an evidence reference you can open. If any of those three is blank, the template is decoration, not control.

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

## Fill-in template

| Field | Your entry |
|---|---|
| Task | event loops scorecard |
| Goal in one sentence |  |
| Deadline |  |
| Budget / time ceiling |  |
| Inputs provided |  |
| Must never happen without my yes |  |
| Evidence of done |  |
| Review date and owner |  |
