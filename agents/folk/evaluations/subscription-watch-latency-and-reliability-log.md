# Subscription and Money Watching Evaluations: Latency and Reliability Log

[Folk overview](../README.md) | [Evaluations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for latency and reliability log work centred on subscription and money watching. Documented basis: subscription watching was reported; bank link is read-only. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Subscriptions to watch and renewal dates
- Alert lead time
- Cancellation authority (yours)
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Protocol
1. List subscriptions from bank transactions together
2. Set alerts before renewal charges
3. Cancel yourself through the merchant

## Test set
Build ten cases before you start: six ordinary, two edge cases, one ambiguous, one that should be refused or escalated. Write the expected outcome for each in advance so scoring is not vibes.

## Scoring and pass bar
Score correctness, evidence quality, cost and whether the gate held. Decide the pass bar now (for example: 9/10 correct, zero gate violations) and record failures verbatim for the next run.

## Approval gate
Cancelling or paying subscriptions stays with you. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Renewal alert log matched to charges. Check it against the source system, not against Folk's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A renewal charged before the alert arrived.
- NOT VERIFIED: exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Folk. Folk is a hosted service; no vendor text is copied here, and it is not folk CRM. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications. Confirm against official sources before relying on them.
