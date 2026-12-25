# Event-Watching Loops Accessibility: Voice-first Path

[Comma overview](../README.md) | [Accessibility index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for voice-first path work centred on event-watching loops. Documented basis: Loops watch for events and message only on change. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- The exact event that counts as a change
- Check cadence and quiet hours
- Expiry date or maximum number of alerts
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Barrier and setup
Name the exact barrier (voice-first path) and the assistive setup you will test with. Where Comma's support for that setup is not documented in the overview pages, treat it as NOT VERIFIED and test before depending on it.

## Test sequence
1. Write the Loop spec with trigger, quiet rule and stop condition
2. Test it against a known non-change to prove it stays silent
3. Review the first three alerts by hand before trusting silence

## Fallback path
Keep a second route to the same outcome (another channel, a human, or a manual step) and write down when to switch. An accessible path that fails silently is worse than a slower path that reports.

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
