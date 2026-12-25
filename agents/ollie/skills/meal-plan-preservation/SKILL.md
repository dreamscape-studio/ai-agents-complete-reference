---
name: ollie-meal-plan-preservation
description: "Historical/migration skill: keep the household's meal knowledge after the meal-planning help ends. Ollie shut down 2026-11-06; use for preservation, migration, or replacement evaluation, never as a live Ollie procedure."
---

# Skill: Meal plan preservation

[Ollie overview](../../README.md) | [Skills index](../README.md)

> **Historical / migration reference:** Ollie shut down effective 2026-11-06. Nothing here presents Ollie as currently available. Use this material to understand what it did, preserve family workflows, export or archive what remains, and evaluate replacements. Unconfirmed details are marked NOT VERIFIED.

Ollie was a text-message family assistant (historically SMS, MMS, RCS and iMessage) with shared family briefings, email monitoring, calendar help, reminders, meal planning and grocery lists. That service is closed.

## Purpose

Keep the household's meal knowledge after the meal-planning help ends. This skill exists because the text-message assistant that once carried part of this work closed on 2026-11-06; the job now is to preserve the workflow in household-owned form or rebuild it deliberately elsewhere.

## When to use it

- During the first month after the shutdown, while recollection and old threads are still available.
- Again whenever a replacement service is adopted, changed, or itself shows continuity risk.
- Before granting any new agent access to family email, calendars, or children's routines.

## Inputs to gather first

- Saved meal plans
- grocery lists
- dietary notes
- the separate meals app data if any

## Procedure

1. Export or transcribe favourite rotations, dietary constraints, and pantry staples.
2. Note which plans came from the main text assistant and which from the separate meals app.
3. Store the result where the cook actually looks, not in a migration folder nobody opens.

## Output and evidence

A meal file with rotations, constraints, staples, and last-used dates. Keep the output with the household records, dated, so a later reader can tell what was verified and what was remembered. Anything you could not confirm stays labelled NOT VERIFIED.

## Pitfall this skill guards against

Preserving recipes but losing the constraints that made them usable on weeknights.

## Done when

- The output above exists and a second household member has read it.
- Open gaps are written as tasks with owners, not left as assumptions.
- No step depends on Ollie being reachable; if a step names the old text thread, it is reading history, not sending to a live service.

## Worked example

Scenario: rebuilding a household routine that used to run itself, from old threads and memory, before the details fade. The job is keep the household's meal knowledge after the meal-planning help ends. Run it by hand or with a replacement you have chosen, using the historical Ollie workflow as the specification — Ollie itself shut down on 2026-11-06 and cannot execute any step.

Inputs handed over:
- Saved meal plans — as it stands today, checked before sending
- Grocery lists — complete, including the awkward exceptions
- Dietary notes — the actual item for this run, not the category name
- The separate meals app data if any — named concretely, with dates or versions where they exist
- Plus, stated up front: what the old workflow actually did weekly, which records survive, and who must be able to run the replacement.

Request: "Rebuild this without Ollie: Keep the household's meal knowledge after the meal-planning help ends. Show me the plan first and flag anything you cannot confirm as NOT VERIFIED."

Output that counts: A meal file with rotations, constraints, staples, and last-used dates, produced for the Tuesday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — preserving recipes but losing the constraints that made them usable on weeknights.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The replacement is chosen for its feature list while the one workflow you relied on is missing or paywalled.** Recovery: test the replacement against your three most-used workflows before committing data or money.
- **Records are exported but never opened, so gaps surface only after the old access is gone.** Recovery: open and spot-check the export the day it arrives; log missing pieces while recovery is still possible.
- **The household keeps two systems half-alive, so neither is trusted.** Recovery: run in parallel for a fixed window with a named cutover date, then retire one deliberately.

## Verification checklist

- [ ] The evidence this skill promises actually exists: a meal file with rotations, constraints, staples, and last-used dates.
- [ ] The middle step was really done, not skipped: "note which plans came from the main text assistant and which from the separate meals app".
- [ ] The export was opened and spot-checked against memory.
- [ ] The replacement passed the three most-used workflows in a real trial.
- [ ] A cutover date and an owner for it are written down.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Exported family data is treated as sensitive from the moment it exists: stored deliberately, shared narrowly.
- A replacement service gets the least access that proves it works; full history is migrated last, not first.
- Nothing in the migration depends on a closed service being reachable.
- Ollie-specific boundary: Ollie is closed — it shut down effective 2026-11-06 — so this skill is historical/migration reference only and must never be run as a live Ollie procedure or depend on the old text thread answering. Post-shutdown data-deletion timing and export format beyond the promised text export are NOT VERIFIED; treat any surviving family data as sensitive and keep it under household control (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

This skill sits on documented Ollie capability: (historical) meal planning and grocery lists, plus the separate Ollie for Meals app; and (historical) family memory around schools, routines and household context (see [capabilities](../../capabilities.md)). The safety rules above follow [Ollie safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Ollie sources.
