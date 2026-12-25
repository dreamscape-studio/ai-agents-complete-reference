# Large-text approvals — Hark Pro accessibility

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../capabilities.md), [pricing and limits](../pricing-and-limits.md) and [sources](../sources.md).

## When to use

Use this when making approval cards readable with large text and plain totals. It is grounded in Hark Pro's documented surfaces: Handoff cloud browser, Projects, Panels, Action Buttons, persistent memory, the encrypted vault, Slack and iMessage/RCS surfaces, and approval checks. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The access need in plain terms for making approval cards readable with large text and plain totals: input, output, timing
- Formats that must never be the only option (image-only, audio-only, timed)
- How approvals and totals must be presented to be checkable
- A low-stakes test task with a known correct result
- Where the standing the standing accessibility preference record will live

## Steps

1. State the access need plainly for making approval cards readable with large text and plain totals: input method, output format, timing, and anything that must never be image-only or audio-only.
2. Ask Hark Pro to repeat the arrangement back and to flag any step it cannot present in the required format.
3. Test with a low-stakes real task, checking that approvals, totals and confirmations are readable in the chosen format.
4. Fix friction at the rule level (standing preference), not per task, so the next request inherits the fix.
5. Keep the standing accessibility preference record as the standing record and re-test it after app updates or channel changes.

## Approval gate

Stop and get an explicit yes before approving a payment you could not read clearly. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the standing accessibility preference record exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Hark Pro's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- Usage quotas are published only as tier multiples, so no exact task allowance is assumed; country availability and Hark Card general availability are NOT VERIFIED.
- Whether Hark Pro supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is approving a payment you could not read clearly; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.

## Related

- [All Hark Pro accessibility](README.md)
- [Hark Pro overview](../README.md)
- [Safety and privacy](../safety-and-privacy.md)
