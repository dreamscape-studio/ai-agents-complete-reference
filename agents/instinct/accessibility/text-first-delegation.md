# Text-first delegation — Instinct accessibility

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../capabilities.md), [pricing and limits](../pricing-and-limits.md) and [sources](../sources.md).

## When to use

Use this when delegating entirely by text with clear totals and confirmations. It is grounded in Instinct's documented surfaces: conversational errands by text and phone, restaurant and travel handling, rescheduling, bill sorting and payment after approval, and connected email, calendar, documents and shopping apps. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The access need in plain terms for delegating entirely by text with clear totals and confirmations: input, output, timing
- Formats that must never be the only option (image-only, audio-only, timed)
- How approvals and totals must be presented to be checkable
- A low-stakes test task with a known correct result
- Where the standing the text delegation preference record will live

## Steps

1. State the access need plainly for delegating entirely by text with clear totals and confirmations: input method, output format, timing, and anything that must never be image-only or audio-only.
2. Ask Instinct to repeat the arrangement back and to flag any step it cannot present in the required format.
3. Test with a low-stakes real task, checking that approvals, totals and confirmations are readable in the chosen format.
4. Fix friction at the rule level (standing preference), not per task, so the next request inherits the fix.
5. Keep the text delegation preference record as the standing record and re-test it after app updates or channel changes.

## Approval gate

Stop and get an explicit yes before approving amounts you could not read. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the text delegation preference record exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Instinct's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- General availability, the exact WhatsApp country list, future pricing and the full third-party catalogue are NOT VERIFIED; current free status is a dated snapshot, not a promise.
- Whether Instinct supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is approving amounts you could not read; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.

## Related

- [All Instinct accessibility](README.md)
- [Instinct overview](../README.md)
- [Safety and privacy](../safety-and-privacy.md)
