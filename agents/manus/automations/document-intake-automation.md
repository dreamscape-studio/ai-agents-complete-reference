# Document intake automation — Manus automation

> Unofficial community reference, checked 2026-12-25. Not affiliated with Manus or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../capabilities.md), [pricing and limits](../pricing-and-limits.md) and [sources](../sources.md).

## When to use

Use this when extracting and filing incoming documents with spot checks. It is grounded in Manus's documented surfaces: Wide Research, long multi-step cloud-sandbox tasks, web/mobile/game builds, slides and media, data analysis, cloud browser and Browser Operator, automations, Mail Manus, connectors, Manus Studio and the API. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The goal for extracting and filing incoming documents with spot checks in one sentence, with deadline and timezone
- Source records or links Manus should work from, and what it must not use
- Budget, volume or time ceiling, and how it counts toward your monthly limit
- The must-not list: people, merchants, data or terms that are out of bounds
- Where the intake log with extraction checks will be filed outside Manus

## Steps

1. Define the trigger, the silence condition, and the maximum run frequency for extracting and filing incoming documents with spot checks before switching anything on.
2. Run it report-only for the first cycle so false positives surface while they are still harmless.
3. Add one write action at a time, each with the approval gate below, and keep an off switch a human can reach without Manus.
4. Cap cost and volume per run, and make the automation stop and report rather than retry when the source data looks wrong.
5. Review the first month of outputs, delete rules that never fired usefully, and keep the intake log with extraction checks as the run record.

## Approval gate

Stop and get an explicit yes before filing sensitive documents wrongly. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the intake log with extraction checks exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Manus's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- There is no fixed published per-task credit price, the upper credit-tier ladder is NOT VERIFIED, and continuity after the 2026 ownership disruption must not be assumed.
- Whether Manus supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is filing sensitive documents wrongly; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.

## Related

- [All Manus automations](README.md)
- [Manus overview](../README.md)
- [Safety and privacy](../safety-and-privacy.md)
