# Price Watch Skill Accessibility: Colour-independent Status

[Folk overview](../README.md) | [Accessibility index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for colour-independent status work centred on price watch skill. Documented basis: a price watch is a named example skill. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Item, target price and acceptable sellers
- Check cadence and alert threshold
- Expiry date
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## Barrier and setup
Name the exact barrier (colour-independent status) and the assistive setup you will test with. Where Folk's support for that setup is not documented in the overview pages, treat it as NOT VERIFIED and test before depending on it.

## Test sequence
1. Set target and expiry before starting
2. Verify one alert against the live store page
3. Decide purchase authority in advance

## Fallback path
Keep a second route to the same outcome (another channel, a human, or a manual step) and write down when to switch. An accessible path that fails silently is worse than a slower path that reports.

## Approval gate
Purchasing waits for your yes on item, seller and total. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Alert matched to live price with timestamp. Check it against the source system, not against Folk's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Buying at a stale price from an old alert.
- NOT VERIFIED: exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Folk. Folk is a hosted service; no vendor text is copied here, and it is not folk CRM. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications. Confirm against official sources before relying on them.
