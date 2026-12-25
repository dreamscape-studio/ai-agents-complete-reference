---
name: ollie-subscription-refund-check
description: "Historical/migration skill: verify the promised refund for partial or unused months actually arrived. Ollie shut down 2026-11-06; use for preservation, migration, or replacement evaluation, never as a live Ollie procedure."
---

# Skill: Subscription refund check

[Ollie overview](../../README.md) | [Skills index](../README.md)

> **Historical / migration reference:** Ollie shut down effective 2026-11-06. Nothing here presents Ollie as currently available. Use this material to understand what it did, preserve family workflows, export or archive what remains, and evaluate replacements. Unconfirmed details are marked NOT VERIFIED.

Ollie was a text-message family assistant (historically SMS, MMS, RCS and iMessage) with shared family briefings, email monitoring, calendar help, reminders, meal planning and grocery lists. That service is closed.

## Purpose

Verify the promised refund for partial or unused months actually arrived. This skill exists because the text-message assistant that once carried part of this work closed on 2026-11-06; the job now is to preserve the workflow in household-owned form or rebuild it deliberately elsewhere.

## When to use it

- During the first month after the shutdown, while recollection and old threads are still available.
- Again whenever a replacement service is adopted, changed, or itself shows continuity risk.
- Before granting any new agent access to family email, calendars, or children's routines.

## Inputs to gather first

- Last invoices
- card or bank statements
- shutdown notice wording

## Procedure

1. Identify the final billing period and any prepaid unused portion.
2. Match the refund against statements rather than memory.
3. If it is missing, write to the maker with invoice dates and amounts, keeping copies.

## Output and evidence

A statement line, or a dated enquiry with invoice references. Keep the output with the household records, dated, so a later reader can tell what was verified and what was remembered. Anything you could not confirm stays labelled NOT VERIFIED.

## Pitfall this skill guards against

Assuming cancelled billing means money already returned.

## Done when

- The output above exists and a second household member has read it.
- Open gaps are written as tasks with owners, not left as assumptions.
- No step depends on Ollie being reachable; if a step names the old text thread, it is reading history, not sending to a live service.

## Worked example

Scenario: a USD 64 charge from a vendor you half-recognise, due Tuesday, with the receipt sitting in email. The job is verify the promised refund for partial or unused months actually arrived. Run it by hand or with a replacement you have chosen, using the historical Ollie workflow as the specification — Ollie itself shut down on 2026-11-06 and cannot execute any step.

Inputs handed over:
- Last invoices — named concretely, with dates or versions where they exist
- Card or bank statements — as it stands today, checked before sending
- Shutdown notice wording — complete, including the awkward exceptions
- Plus, stated up front: the exact amount, currency, due date and the account it would leave.

Request: "Rebuild this without Ollie: Verify the promised refund for partial or unused months actually arrived. Show me the plan first and flag anything you cannot confirm as NOT VERIFIED."

Output that counts: A statement line, or a dated enquiry with invoice references, produced for the Tuesday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — assuming cancelled billing means money already returned.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The amount in the summary is rounded or in the wrong currency, so approval is given for a different sum than the one charged.** Recovery: stop before approving, demand the unrounded figure with currency and fees itemised, and re-approve only the corrected total.
- **A recurring charge is treated as one-off, so cancelling or approving once silently repeats next cycle.** Recovery: ask explicitly whether it renews, on what date, and record the renewal date in your own calendar before deciding.
- **The agent reports success from its own summary while the provider still shows the charge pending or failed.** Recovery: check the provider or bank view directly; treat the task as open until the provider-side status matches.

## Verification checklist

- [ ] The evidence this skill promises actually exists: a statement line, or a dated enquiry with invoice references.
- [ ] The middle step was really done, not skipped: "match the refund against statements rather than memory".
- [ ] The amount, currency and recipient match the source document digit for digit.
- [ ] Whether the charge recurs, and its next date, is stated explicitly.
- [ ] The provider-side record (bank, store or billing page) shows the same status the agent reported.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Never approve a payment whose total, currency and recipient are not all shown in the same prompt.
- Set a hard ceiling for this skill in advance; anything above it is decided by you outside the chat, not negotiated inside it.
- Card numbers, bank logins and one-time codes never enter the conversation, even if the agent asks to 'just confirm' them.
- Ollie-specific boundary: Ollie is closed — it shut down effective 2026-11-06 — so this skill is historical/migration reference only and must never be run as a live Ollie procedure or depend on the old text thread answering. Post-shutdown data-deletion timing and export format beyond the promised text export are NOT VERIFIED; treat any surviving family data as sensitive and keep it under household control (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

This skill sits on documented Ollie capability: the shutdown notice's promised data export by text and subscription refunds (see [capabilities](../../capabilities.md)). The safety rules above follow [Ollie safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Ollie sources.
