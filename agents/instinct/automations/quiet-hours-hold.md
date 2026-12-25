# Quiet-hours hold — Instinct automation

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../capabilities.md), [pricing and limits](../pricing-and-limits.md) and [sources](../sources.md).

## When to use

Use this when holding non-urgent messages during quiet hours with a morning digest. It is grounded in Instinct's documented surfaces: conversational errands by text and phone, restaurant and travel handling, rescheduling, bill sorting and payment after approval, and connected email, calendar, documents and shopping apps. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The goal for holding non-urgent messages during quiet hours with a morning digest in one sentence, with deadline and timezone
- Source records or links Instinct should work from, and what it must not use
- Budget, volume or time ceiling, and how it counts toward your monthly limit
- The must-not list: people, merchants, data or terms that are out of bounds
- Where the held digest with release time will be filed outside Instinct

## Steps

1. Define the trigger, the silence condition, and the maximum run frequency for holding non-urgent messages during quiet hours with a morning digest before switching anything on.
2. Run it report-only for the first cycle so false positives surface while they are still harmless.
3. Add one write action at a time, each with the approval gate below, and keep an off switch a human can reach without Instinct.
4. Cap cost and volume per run, and make the automation stop and report rather than retry when the source data looks wrong.
5. Review the first month of outputs, delete rules that never fired usefully, and keep the held digest with release time as the run record.

## Approval gate

Stop and get an explicit yes before escalating non-urgent items overnight. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the held digest with release time exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Instinct's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- General availability, the exact WhatsApp country list, future pricing and the full third-party catalogue are NOT VERIFIED; current free status is a dated snapshot, not a promise.
- Whether Instinct supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is escalating non-urgent items overnight; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.

## Related

- [All Instinct automations](README.md)
- [Instinct overview](../README.md)
- [Safety and privacy](../safety-and-privacy.md)
