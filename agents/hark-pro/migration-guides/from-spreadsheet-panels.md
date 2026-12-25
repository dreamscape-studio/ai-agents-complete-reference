# From spreadsheets to Panels — Hark Pro migration-guide

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../capabilities.md), [pricing and limits](../pricing-and-limits.md) and [sources](../sources.md).

## When to use

Use this when replacing a tracking spreadsheet with a Panel fed by the same source. It is grounded in Hark Pro's documented surfaces: Handoff cloud browser, Projects, Panels, Action Buttons, persistent memory, the encrypted vault, Slack and iMessage/RCS surfaces, and approval checks. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The goal for replacing a tracking spreadsheet with a Panel fed by the same source in one sentence, with deadline and timezone
- Source records or links Hark Pro should work from, and what it must not use
- Budget, volume or time ceiling, and how it counts toward your monthly limit
- The must-not list: people, merchants, data or terms that are out of bounds
- Where the Panel checked cell-by-cell against the sheet will be filed outside Hark Pro

## Steps

1. Inventory what must move for replacing a tracking spreadsheet with a Panel fed by the same source: records, rules, connections, and anything that exists only inside the old setup.
2. Export or copy everything first and verify the copies open correctly before changing the live setup.
3. Move in the order least-sensitive first, re-testing each piece against its source before moving the next.
4. Keep the old route available until the new one has passed one real, low-stakes run end to end.
5. Close with the Panel checked cell-by-cell against the sheet: what moved, what was deliberately left behind, and how to roll back if the move misbehaves.

## Approval gate

Stop and get an explicit yes before deleting the spreadsheet before a month of parallel running. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the Panel checked cell-by-cell against the sheet exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Hark Pro's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- Usage quotas are published only as tier multiples, so no exact task allowance is assumed; country availability and Hark Card general availability are NOT VERIFIED.
- Whether Hark Pro supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is deleting the spreadsheet before a month of parallel running; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.

## Related

- [All Hark Pro migration-guides](README.md)
- [Hark Pro overview](../README.md)
- [Safety and privacy](../safety-and-privacy.md)
