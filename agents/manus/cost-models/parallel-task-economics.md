# Parallel task economics — Manus cost-model

> Unofficial community reference, checked 2026-12-25. Not affiliated with Manus or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../capabilities.md), [pricing and limits](../pricing-and-limits.md) and [sources](../sources.md).

## When to use

Use this when modelling parallel tasks against serial credit and time cost. It is grounded in Manus's documented surfaces: Wide Research, long multi-step cloud-sandbox tasks, web/mobile/game builds, slides and media, data analysis, cloud browser and Browser Operator, automations, Mail Manus, connectors, Manus Studio and the API. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- Dated published prices for every layer of modelling parallel tasks against serial credit and time cost, with source links
- Expected monthly volume in tasks, seats, credits or purchases
- Top-up, overflow and third-party fee rules as published
- Your monthly ceiling and the action it triggers when crossed
- Actuals from the last cycle, if any, for the parallel economics sheet

## Steps

1. List every cost layer for modelling parallel tasks against serial credit and time cost: plan price, usage or credits, top-ups, third-party fees, and purchases made on your behalf.
2. Use dated published prices only, and mark any figure you could not confirm on an official page as NOT VERIFIED.
3. Model three volumes (light, expected, heavy month) so the decision does not depend on one optimistic guess.
4. Add the human review minutes as a cost; an agent that needs constant checking is not free labour.
5. Keep the parallel economics sheet updated with actuals each month and set the ceiling that triggers a downgrade or stop.

## Approval gate

Stop and get an explicit yes before parallelising without consistency checks. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the parallel economics sheet exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Manus's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- There is no fixed published per-task credit price, the upper credit-tier ladder is NOT VERIFIED, and continuity after the 2026 ownership disruption must not be assumed.
- Whether Manus supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is parallelising without consistency checks; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.

## Related

- [All Manus cost-models](README.md)
- [Manus overview](../README.md)
- [Safety and privacy](../safety-and-privacy.md)
