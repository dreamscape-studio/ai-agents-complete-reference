# Moving off WhatsApp channel — Instinct migration-guide

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../capabilities.md), [pricing and limits](../pricing-and-limits.md) and [sources](../sources.md).

## When to use

Use this when moving delegation from WhatsApp to Signal, Telegram, RCS or the app. It is grounded in Instinct's documented surfaces: conversational errands by text and phone, restaurant and travel handling, rescheduling, bill sorting and payment after approval, and connected email, calendar, documents and shopping apps. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The goal for moving delegation from WhatsApp to Signal, Telegram, RCS or the app in one sentence, with deadline and timezone
- Source records or links Instinct should work from, and what it must not use
- Budget, volume or time ceiling, and how it counts toward your monthly limit
- The must-not list: people, merchants, data or terms that are out of bounds
- Where the channel migration record with tests will be filed outside Instinct

## Steps

1. Inventory what must move for moving delegation from WhatsApp to Signal, Telegram, RCS or the app: records, rules, connections, and anything that exists only inside the old setup.
2. Export or copy everything first and verify the copies open correctly before changing the live setup.
3. Move in the order least-sensitive first, re-testing each piece against its source before moving the next.
4. Keep the old route available until the new one has passed one real, low-stakes run end to end.
5. Close with the channel migration record with tests: what moved, what was deliberately left behind, and how to roll back if the move misbehaves.

## Approval gate

Stop and get an explicit yes before losing approval history in the move. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the channel migration record with tests exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Instinct's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- General availability, the exact WhatsApp country list, future pricing and the full third-party catalogue are NOT VERIFIED; current free status is a dated snapshot, not a promise.
- Whether Instinct supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is losing approval history in the move; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.

## Related

- [All Instinct migration-guides](README.md)
- [Instinct overview](../README.md)
- [Safety and privacy](../safety-and-privacy.md)
