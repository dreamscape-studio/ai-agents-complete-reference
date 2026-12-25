# Google Read-Only Access Localization: Names and Transliteration

[Folk overview](../README.md) | [Localization index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

## When to use this
Use it for names and transliteration work centred on google read-only access. Documented basis: Google read-only access can see but never send, edit or delete per privacy policy. Skip it when a one-line manual action is faster, or when the underlying connection has not been scoped yet.

## Inputs to gather first
- Which Google data is visible
- Tasks read-only can and cannot do
- When write access would be requested
- Your ceiling for this run (money, time or message volume) and the deadline with its timezone.

## What to pin down
Locale is more than language: date order, decimal separators, currency placement, name order, holiday calendars and timezone names all change meaning. State your locale explicitly in standing rules.

## Test sequence
1. Verify read-only by asking for an edit and expecting refusal or draft
2. Use drafts you send yourself
3. Re-review scopes quarterly

## Acceptance phrases
Test with phrases containing a date, an amount, a name with diacritics and a deadline across a timezone boundary. Any silent conversion is a failure, even if the sentence reads smoothly.

## Approval gate
Granting write access is a separate deliberate decision. Nothing that spends money, sends in your name, books, cancels or widens access proceeds on a summary alone: you see the exact recipient, total or wording first and say yes explicitly.

## Evidence of done
Read-only test result recorded. Check it against the source system, not against Folk's own summary of itself.

## Limits
- Documented capability is a vendor claim, not independently tested performance in this reference.
- Main risk for this topic: Assuming read-only while a broader scope was granted.
- NOT VERIFIED: exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications.

---
Original material for this unofficial reference under the repository MIT licence; not affiliated with Folk. Folk is a hosted service; no vendor text is copied here, and it is not folk CRM. Checked 2026-12-25. Unconfirmed items: NOT VERIFIED - exact daily quotas, watcher and call allowances, current availability of earlier-reported assistant features, and security certifications. Confirm against official sources before relying on them.
