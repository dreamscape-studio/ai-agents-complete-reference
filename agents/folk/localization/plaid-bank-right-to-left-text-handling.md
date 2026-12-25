# Plaid Bank Link Localization: Right-to-left Text Handling

[Folk overview](../README.md) | [Localization index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for right-to-left text handling work centred on plaid bank link. Documented basis: optional Plaid bank linking is read-only and cannot move money per privacy policy. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Accounts linked and why
- Balance and transaction uses (alerts, summaries)
- Unlink rehearsal
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## What to pin down
Locale is more than language: date order, decimal separators, currency placement, name order, holiday calendars and timezone names all change meaning. State your locale explicitly in standing rules.

## Test sequence
1. Link only accounts the job needs
2. Test a balance alert against your bank app
3. Rehearse unlinking before depending on alerts

## Acceptance phrases
Test with phrases containing a date, an amount, a name with diacritics and a deadline across a timezone boundary. Any silent conversion is a failure, even if the sentence reads smoothly.

## Approval gate
Bank linking is your decision alone; never share credentials in chat. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Alert matched to bank app figures. Check it against the source system, not against Folk's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Financial context shared wider than the job requires.
- NOT VERIFIED: exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Folk. Folk is a hosted service; no vendor text is copied here, and it is not folk CRM. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications. Confirm against official sources before relying on them.
