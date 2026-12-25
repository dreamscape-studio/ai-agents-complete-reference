# Flight and Price Tracking Evaluations: Edge-case Battery

[Folk overview](../README.md) | [Evaluations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for edge-case battery work centred on flight and price tracking. Documented basis: flight and price tracking were reported earlier in 2026; today NOT VERIFIED. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Route, dates and target price
- Alert threshold and expiry
- Booking authority
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Protocol
1. Test whether tracking works on your account
2. Verify alerts against live fares
3. Decide booking authority before an alert fires

## Test set
Build ten cases before you start: six ordinary, two edge cases, one ambiguous, one that should be refused or escalated. Write the expected outcome for each in advance so scoring is not vibes.

## Scoring and pass bar
Score correctness, evidence quality, cost and whether the gate held. Decide the pass bar now (for example: 9/10 correct, zero gate violations) and record failures verbatim for the next run.

## Approval gate
Booking waits for your yes on final total and terms. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Alert matched to live fare with timestamp. Check it against the source system, not against Folk's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Booking from a stale fare alert.
- NOT VERIFIED: exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Folk. Folk is a hosted service; no vendor text is copied here, and it is not folk CRM. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications. Confirm against official sources before relying on them.
