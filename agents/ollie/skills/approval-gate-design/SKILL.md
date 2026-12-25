---
name: ollie-approval-gate-design
description: "Historical/migration skill: decide what a replacement may do alone, what needs a yes, and what is never allowed. Ollie shut down 2026-11-06; use for preservation, migration, or replacement evaluation, never as a live Ollie procedure."
---

# Skill: Approval gate design

[Ollie overview](../../README.md) | [Skills index](../README.md)

> **Historical / migration reference:** Ollie shut down effective 2026-11-06. Nothing here presents Ollie as currently available. Use this material to understand what it did, preserve family workflows, export or archive what remains, and evaluate replacements. Unconfirmed details are marked NOT VERIFIED.

Ollie was a text-message family assistant (historically SMS, MMS, RCS and iMessage) with shared family briefings, email monitoring, calendar help, reminders, meal planning and grocery lists. That service is closed.

## Purpose

Decide what a replacement may do alone, what needs a yes, and what is never allowed. This skill exists because the text-message assistant that once carried part of this work closed on 2026-11-06; the job now is to preserve the workflow in household-owned form or rebuild it deliberately elsewhere.

## When to use it

- During the first month after the shutdown, while recollection and old threads are still available.
- Again whenever a replacement service is adopted, changed, or itself shows continuity risk.
- Before granting any new agent access to family email, calendars, or children's routines.

## Inputs to gather first

- Workflow inventory
- money and messaging risks

## Procedure

1. Classify actions: draft, send, book, pay, delete, share.
2. Require explicit approval for sending in a family member's name and for any spend.
3. Write the gates down and make the replacement repeat them back.

## Output and evidence

A signed-off approval matrix tested with one draft-only task. Keep the output with the household records, dated, so a later reader can tell what was verified and what was remembered. Anything you could not confirm stays labelled NOT VERIFIED.

## Pitfall this skill guards against

Inheriting the old trust level on day one with a new vendor.

## Done when

- The output above exists and a second household member has read it.
- Open gaps are written as tasks with owners, not left as assumptions.
- No step depends on Ollie being reachable; if a step names the old text thread, it is reading history, not sending to a live service.

## Worked example

Scenario: a Thursday that must fit a 09:30 deadline, two follow-ups owed to Mei, and one task that has slipped three times. The job is decide what a replacement may do alone, what needs a yes, and what is never allowed. Run it by hand or with a replacement you have chosen, using the historical Ollie workflow as the specification — Ollie itself shut down on 2026-11-06 and cannot execute any step.

Inputs handed over:
- Workflow inventory — the actual item for this run, not the category name
- Money and messaging risks — named concretely, with dates or versions where they exist
- Plus, stated up front: the fixed points that cannot move, the one outcome that makes the day count, and what may be dropped.

Request: "Rebuild this without Ollie: Decide what a replacement may do alone, what needs a yes, and what is never allowed. Show me the plan first and flag anything you cannot confirm as NOT VERIFIED."

Output that counts: A signed-off approval matrix tested with one draft-only task, produced for the Thursday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — inheriting the old trust level on day one with a new vendor.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The plan is a list of everything, sequenced by nothing, so the deadline item is reached last.** Recovery: require the plan to sequence by deadline and dependency, and to name what is deliberately dropped.
- **Reminders multiply until they are ignored, including the one that mattered.** Recovery: cap reminder count per item and escalate by changing channel or owner, not by repeating louder.
- **A slipped task is rescheduled unchanged for the fourth time.** Recovery: shrink it, delegate it, or kill it explicitly; a fourth identical reschedule is a decision to avoid.

## Verification checklist

- [ ] The evidence this skill promises actually exists: a signed-off approval matrix tested with one draft-only task.
- [ ] The middle step was really done, not skipped: "require explicit approval for sending in a family member's name and for any spend".
- [ ] Fixed points and deadlines appear in the plan at their real times.
- [ ] Every follow-up names its owner and next date.
- [ ] Dropped items are listed as dropped, not silently missing.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- A plan that contacts other people still passes the approval gate before any message is sent.
- Proactive check-ins stay inside the hours and channels you set; quiet hours are a boundary, not a suggestion.
- Personal notes captured for planning are not quoted back to other people as context.
- Ollie-specific boundary: Ollie is closed — it shut down effective 2026-11-06 — so this skill is historical/migration reference only and must never be run as a live Ollie procedure or depend on the old text thread answering. Post-shutdown data-deletion timing and export format beyond the promised text export are NOT VERIFIED; treat any surviving family data as sensitive and keep it under household control (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

This skill sits on documented Ollie capability: the shutdown notice's promised data export by text and subscription refunds (see [capabilities](../../capabilities.md)). The safety rules above follow [Ollie safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Ollie sources.
