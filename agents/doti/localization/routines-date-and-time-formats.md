# Scheduled Routines Localization: Date and Time Formats

[Doti overview](../README.md) | [Localization index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for date and time formats work centred on scheduled routines. Documented basis: routines run on a schedule, such as a weekday headline roundup. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Cadence, timezone and quiet days
- Content ranked by decision value
- Stop condition or review date
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## What to pin down
Locale is more than language: date order, decimal separators, currency placement, name order, holiday calendars and timezone names all change meaning. State your locale explicitly in standing rules.

## Test sequence
1. Define one routine with a hard length cap
2. Review a week of outputs and cut filler sections
3. Set a monthly review to keep, tune or delete

## Acceptance phrases
Test with phrases containing a date, an amount, a name with diacritics and a deadline across a timezone boundary. Any silent conversion is a failure, even if the sentence reads smoothly.

## Approval gate
Routines inform by default; actions they suggest need separate confirmation. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Seven routine outputs with keep/cut marks. Check it against the source system, not against Doti's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: A routine that keeps acting on stale instructions for months.
- NOT VERIFIED: models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Doti. Doti is a hosted service; no vendor text is copied here. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - models used, API/MCP access, group-chat support, quotas, higher-tier pricing and country availability. Confirm against official sources before relying on them.
