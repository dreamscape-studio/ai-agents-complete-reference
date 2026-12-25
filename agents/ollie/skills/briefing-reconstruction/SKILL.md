---
name: ollie-briefing-reconstruction
description: "Historical/migration skill: rebuild the shared morning briefing as a household-owned artifact. Ollie shut down 2026-11-06; use for preservation, migration, or replacement evaluation, never as a live Ollie procedure."
---

# Skill: Briefing reconstruction

[Ollie overview](../../README.md) | [Skills index](../README.md)

> **Historical / migration reference:** Ollie shut down effective 2026-11-06. Nothing here presents Ollie as currently available. Use this material to understand what it did, preserve family workflows, export or archive what remains, and evaluate replacements. Unconfirmed details are marked NOT VERIFIED.

Ollie was a text-message family assistant (historically SMS, MMS, RCS and iMessage) with shared family briefings, email monitoring, calendar help, reminders, meal planning and grocery lists. That service is closed.

## Purpose

Rebuild the shared morning briefing as a household-owned artifact. This skill exists because the text-message assistant that once carried part of this work closed on 2026-11-06; the job now is to preserve the workflow in household-owned form or rebuild it deliberately elsewhere.

## When to use it

- During the first month after the shutdown, while recollection and old threads are still available.
- Again whenever a replacement service is adopted, changed, or itself shows continuity risk.
- Before granting any new agent access to family email, calendars, or children's routines.

## Inputs to gather first

- Sample briefings
- current calendars
- school and work schedules

## Procedure

1. Extract the briefing's sections in order: today, deadlines, conflicts, meals, open asks.
2. Decide which sections a replacement must produce and which a human can write in two minutes.
3. Draft the new briefing from tomorrow's real calendar and compare it with an old sample.

## Output and evidence

A sample briefing for a real day, checked against the source calendars. Keep the output with the household records, dated, so a later reader can tell what was verified and what was remembered. Anything you could not confirm stays labelled NOT VERIFIED.

## Pitfall this skill guards against

Copying the old format so faithfully that nobody notices a section no longer earns its place.

## Done when

- The output above exists and a second household member has read it.
- Open gaps are written as tasks with owners, not left as assumptions.
- No step depends on Ollie being reachable; if a step names the old text thread, it is reading history, not sending to a live service.

## Worked example

Scenario: rebuilding a household routine that used to run itself, from old threads and memory, before the details fade. The job is rebuild the shared morning briefing as a household-owned artifact. Run it by hand or with a replacement you have chosen, using the historical Ollie workflow as the specification — Ollie itself shut down on 2026-11-06 and cannot execute any step.

Inputs handed over:
- Sample briefings — complete, including the awkward exceptions
- Current calendars — the actual item for this run, not the category name
- School and work schedules — named concretely, with dates or versions where they exist
- Plus, stated up front: what the old workflow actually did weekly, which records survive, and who must be able to run the replacement.

Request: "Rebuild this without Ollie: Rebuild the shared morning briefing as a household-owned artifact. Show me the plan first and flag anything you cannot confirm as NOT VERIFIED."

Output that counts: A sample briefing for a real day, checked against the source calendars, produced for the Monday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — copying the old format so faithfully that nobody notices a section no longer earns its place.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The replacement is chosen for its feature list while the one workflow you relied on is missing or paywalled.** Recovery: test the replacement against your three most-used workflows before committing data or money.
- **Records are exported but never opened, so gaps surface only after the old access is gone.** Recovery: open and spot-check the export the day it arrives; log missing pieces while recovery is still possible.
- **The household keeps two systems half-alive, so neither is trusted.** Recovery: run in parallel for a fixed window with a named cutover date, then retire one deliberately.

## Verification checklist

- [ ] The evidence this skill promises actually exists: a sample briefing for a real day, checked against the source calendars.
- [ ] The middle step was really done, not skipped: "decide which sections a replacement must produce and which a human can write in two minutes".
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

This skill sits on documented Ollie capability: (historical) shared family briefings for partners/household members in one thread (see [capabilities](../../capabilities.md)). The safety rules above follow [Ollie safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Ollie sources.
