# Free service true cost — Instinct cost-model

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../capabilities.md), [pricing and limits](../pricing-and-limits.md) and [sources](../sources.md).

## When to use

Use this when modelling true cost while Instinct is free: purchases, carrier charges, review time. It is grounded in Instinct's documented surfaces: conversational errands by text and phone, restaurant and travel handling, rescheduling, bill sorting and payment after approval, and connected email, calendar, documents and shopping apps. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- Dated published prices for every layer of modelling true cost while Instinct is free: purchases, carrier charges, review time, with source links
- Expected monthly volume in tasks, seats, credits or purchases
- Top-up, overflow and third-party fee rules as published
- Your monthly ceiling and the action it triggers when crossed
- Actuals from the last cycle, if any, for the true-cost sheet with monthly actuals

## Steps

1. List every cost layer for modelling true cost while Instinct is free: purchases, carrier charges, review time: plan price, usage or credits, top-ups, third-party fees, and purchases made on your behalf.
2. Use dated published prices only, and mark any figure you could not confirm on an official page as NOT VERIFIED.
3. Model three volumes (light, expected, heavy month) so the decision does not depend on one optimistic guess.
4. Add the human review minutes as a cost; an agent that needs constant checking is not free labour.
5. Keep the true-cost sheet with monthly actuals updated with actuals each month and set the ceiling that triggers a downgrade or stop.

## Approval gate

Stop and get an explicit yes before assuming free means costless. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the true-cost sheet with monthly actuals exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Instinct's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- General availability, the exact WhatsApp country list, future pricing and the full third-party catalogue are NOT VERIFIED; current free status is a dated snapshot, not a promise.
- Whether Instinct supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is assuming free means costless; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.

## Related

- [All Instinct cost-models](README.md)
- [Instinct overview](../README.md)
- [Safety and privacy](../safety-and-privacy.md)
