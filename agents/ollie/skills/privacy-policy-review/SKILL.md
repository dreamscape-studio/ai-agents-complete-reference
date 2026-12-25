---
name: ollie-privacy-policy-review
description: "Historical/migration skill: read what the closed service promised about data, to set the bar for its replacement. Ollie shut down 2026-11-06; use for preservation, migration, or replacement evaluation, never as a live Ollie procedure."
---

# Skill: Historical privacy policy review

[Ollie overview](../../README.md) | [Skills index](../README.md)

> **Historical / migration reference:** Ollie shut down effective 2026-11-06. Nothing here presents Ollie as currently available. Use this material to understand what it did, preserve family workflows, export or archive what remains, and evaluate replacements. Unconfirmed details are marked NOT VERIFIED.

Ollie was a text-message family assistant (historically SMS, MMS, RCS and iMessage) with shared family briefings, email monitoring, calendar help, reminders, meal planning and grocery lists. That service is closed.

## Purpose

Read what the closed service promised about data, to set the bar for its replacement. This skill exists because the text-message assistant that once carried part of this work closed on 2026-11-06; the job now is to preserve the workflow in household-owned form or rebuild it deliberately elsewhere.

## When to use it

- During the first month after the shutdown, while recollection and old threads are still available.
- Again whenever a replacement service is adopted, changed, or itself shows continuity risk.
- Before granting any new agent access to family email, calendars, or children's routines.

## Inputs to gather first

- Privacy policy text
- terms
- farewell notice

## Procedure

1. Extract promises: no sale of personal information, no training on email or calendar content, per its policy.
2. List what the policy did not answer: deletion timing after shutdown is NOT VERIFIED.
3. Turn each gap into a question for replacement vendors.

## Output and evidence

A promise-versus-gap table reused in vendor evaluation. Keep the output with the household records, dated, so a later reader can tell what was verified and what was remembered. Anything you could not confirm stays labelled NOT VERIFIED.

## Pitfall this skill guards against

Quoting a privacy promise as if it were an independent audit.

## Done when

- The output above exists and a second household member has read it.
- Open gaps are written as tasks with owners, not left as assumptions.
- No step depends on Ollie being reachable; if a step names the old text thread, it is reading history, not sending to a live service.

## Worked example

Scenario: an old export containing school names, phone numbers and health notes that someone has asked you to forward 'for context'. The job is read what the closed service promised about data, to set the bar for its replacement. Run it by hand or with a replacement you have chosen, using the historical Ollie workflow as the specification — Ollie itself shut down on 2026-11-06 and cannot execute any step.

Inputs handed over:
- Privacy policy text — named concretely, with dates or versions where they exist
- Terms — as it stands today, checked before sending
- Farewell notice — complete, including the awkward exceptions
- Plus, stated up front: what the recipient actually needs, what must never leave the household, and where the original is kept.

Request: "Rebuild this without Ollie: Read what the closed service promised about data, to set the bar for its replacement. Show me the plan first and flag anything you cannot confirm as NOT VERIFIED."

Output that counts: A promise-versus-gap table reused in vendor evaluation, produced for the Wednesday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — quoting a privacy promise as if it were an independent audit.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **Redaction removes names but leaves phone numbers, school names or dates that re-identify people.** Recovery: search the redacted copy for known identifiers before sending, and record that the search was done.
- **Access is granted for one task and never expires, so a helper keeps seeing family data months later.** Recovery: set an expiry or review date when access is granted, and check it on that date.
- **Deletion is requested from the agent but copies remain in exports, threads or backups.** Recovery: list every place the data lives and confirm deletion or retention in each, marking unconfirmed ones NOT VERIFIED.

## Verification checklist

- [ ] The evidence this skill promises actually exists: a promise-versus-gap table reused in vendor evaluation.
- [ ] The middle step was really done, not skipped: "list what the policy did not answer: deletion timing after shutdown is NOT VERIFIED".
- [ ] The shared copy was searched for known identifiers after redaction.
- [ ] Every access grant has an owner, purpose and expiry.
- [ ] Deletion or retention is confirmed per location, not assumed.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Share the smallest slice that does the job; full exports are never the answer to a small question.
- Children's data gets the strictest boundary: named people, named purpose, expiry date.
- Keep the unredacted original separately, with tighter access than any copy you share.
- Ollie-specific boundary: Ollie is closed — it shut down effective 2026-11-06 — so this skill is historical/migration reference only and must never be run as a live Ollie procedure or depend on the old text thread answering. Post-shutdown data-deletion timing and export format beyond the promised text export are NOT VERIFIED; treat any surviving family data as sensitive and keep it under household control (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

This skill sits on documented Ollie capability: the shutdown notice's promised data export by text and subscription refunds (see [capabilities](../../capabilities.md)). The safety rules above follow [Ollie safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Ollie sources.
