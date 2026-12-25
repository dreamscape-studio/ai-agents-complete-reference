# Music Lesson Schedule Automations: Stop-word Handling

[Fambot overview](../README.md) | [Automations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for stop-word handling work centred on music lesson schedule. Documented basis: lesson schedules and practice expectations arrive by email. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Teacher sender and lesson cadence
- Instrument and book transport
- Make-up lesson rules
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Automation spec
- Trigger: stop-word handling, stated as an observable event or clock time with timezone.
- Action ceiling: what it may prepare versus what it may execute.
- Quiet rule: message you only on change, exception or deadline risk.
- Stop condition: date, count, budget or your stop word, whichever comes first.

## Build sequence
1. Track lesson changes against the family calendar
2. Pack instrument and books with the school bag
3. Log make-up lessons owed

## Runaway guards
Cap repetitions per day, suppress duplicates of the same alert, and require a fresh yes after any error. Review the first week of runs by hand before trusting the cadence.

## Approval gate
Rescheduling lessons is a parent message to the teacher. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Lesson log with changes and make-ups. Check it against the source system, not against Fambot's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Instrument left home on lesson day.
- NOT VERIFIED: which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Fambot. Fambot is a beta family-logistics service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - which integrations beyond Gmail/Google Calendar are live for a new user, future paid pricing, country availability and independent audit status. Confirm against official sources before relying on them.
