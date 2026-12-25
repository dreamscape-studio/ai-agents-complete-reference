# Free Beta and Future Pricing Automations: Expiry and Renewal

[Fambot overview](../README.md) | [Automations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for expiry and renewal work centred on free beta and future pricing. Documented basis: free while in beta with no card; a free and paid tier come later, price unpublished. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Value your family gets weekly
- Price ceiling you would accept
- Features you would lose on a free tier (NOT VERIFIED)
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Automation spec
- Trigger: expiry and renewal, stated as an observable event or clock time with timezone.
- Action ceiling: what it may prepare versus what it may execute.
- Quiet rule: message you only on change, exception or deadline risk.
- Stop condition: date, count, budget or your stop word, whichever comes first.

## Build sequence
1. Log time saved and misses caught during beta
2. Write your ceiling before pricing is announced
3. Decide from the log when paid tiers appear

## Runaway guards
Cap repetitions per day, suppress duplicates of the same alert, and require a fresh yes after any error. Review the first week of runs by hand before trusting the cadence.

## Approval gate
Paying waits for published pricing and your review of the log. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Value log with a pre-written ceiling. Check it against the source system, not against Fambot's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Launch-comment price estimates treated as real pricing.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
