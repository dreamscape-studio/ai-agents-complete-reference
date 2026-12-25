# Quiet Hours and Escalation Failure Modes: Permission Creep

[Comma overview](../README.md) | [Failure Modes index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for permission creep work centred on quiet hours and escalation. Documented basis: routines and Loops can respect quiet hours with escalation rules. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Quiet window per channel
- What counts as urgent enough to break quiet
- Escalation order if you do not respond
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Symptom
Permission Creep while working on quiet hours and escalation: the visible sign is described first, because that is what you will actually notice.

## Likely causes
- Everything marked urgent until quiet hours mean nothing.
- A stale instruction, expired permission or changed external page.
- Ambiguous wording that Comma resolved confidently in the wrong direction.

## Recovery sequence
1. Define urgency in observable terms, not feelings
2. Test one urgent and one non-urgent alert
3. Review every quiet-hours breach monthly

## Blast radius and prevention
Assume anything sent, booked or paid in the window is real until checked at the source. Then add the guard that would have caught it: a gate, a ceiling, a duplicate check or a quieter cadence.

## Approval gate
Breaking quiet hours for spending or sending still needs your yes when you wake. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Breach log with justification for each interruption. Check it against the source system, not against Comma's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Everything marked urgent until quiet hours mean nothing.
- NOT VERIFIED: exact UI labels, quotas and channel parity beyond the overview pages.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Comma. Comma itself is AGPL-3.0, so no Comma code or text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact UI labels, quotas and channel parity beyond the overview pages. Confirm against official sources before relying on them.
