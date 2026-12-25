---
name: ollie-access-revocation
description: "Historical/migration skill: remove the closed service's access to email and calendar accounts. Ollie shut down 2026-11-06; use for preservation, migration, or replacement evaluation, never as a live Ollie procedure."
---

# Skill: Access revocation

[Ollie overview](../../README.md) | [Skills index](../README.md)

> **Historical / migration reference:** Ollie shut down effective 2026-11-06. Nothing here presents Ollie as currently available. Use this material to understand what it did, preserve family workflows, export or archive what remains, and evaluate replacements. Unconfirmed details are marked NOT VERIFIED.

Ollie was a text-message family assistant (historically SMS, MMS, RCS and iMessage) with shared family briefings, email monitoring, calendar help, reminders, meal planning and grocery lists. That service is closed.

## Purpose

Remove the closed service's access to email and calendar accounts. This skill exists because the text-message assistant that once carried part of this work closed on 2026-11-06; the job now is to preserve the workflow in household-owned form or rebuild it deliberately elsewhere.

## When to use it

- During the first month after the shutdown, while recollection and old threads are still available.
- Again whenever a replacement service is adopted, changed, or itself shows continuity risk.
- Before granting any new agent access to family email, calendars, or children's routines.

## Inputs to gather first

- Connected-accounts list
- Google and Microsoft account security pages

## Procedure

1. List every grant: Gmail, Outlook, Google Calendar, Outlook Calendar, Apple Calendar authorisation.
2. Revoke each grant at the provider, not only inside the closed service.
3. Re-check a week later that no grant reappeared and no rule still forwards mail.

## Output and evidence

A revocation register with provider, date, and verification check. Keep the output with the household records, dated, so a later reader can tell what was verified and what was remembered. Anything you could not confirm stays labelled NOT VERIFIED.

## Pitfall this skill guards against

Leaving a defunct vendor holding live mailbox access.

## Done when

- The output above exists and a second household member has read it.
- Open gaps are written as tasks with owners, not left as assumptions.
- No step depends on Ollie being reachable; if a step names the old text thread, it is reading history, not sending to a live service.

## Worked example

Scenario: three connected services where one was linked months ago for a single task and never reviewed since. The job is remove the closed service's access to email and calendar accounts. Run it by hand or with a replacement you have chosen, using the historical Ollie workflow as the specification — Ollie itself shut down on 2026-11-06 and cannot execute any step.

Inputs handed over:
- Connected-accounts list — named concretely, with dates or versions where they exist
- Google and Microsoft account security pages — as it stands today, checked before sending
- Plus, stated up front: the current connection list, what each connection can read versus write, and which are still used weekly.

Request: "Rebuild this without Ollie: Remove the closed service's access to email and calendar accounts. Show me the plan first and flag anything you cannot confirm as NOT VERIFIED."

Output that counts: A revocation register with provider, date, and verification check, produced for the Monday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — leaving a defunct vendor holding live mailbox access.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **A connection granted for reading quietly carries write or send scope, so a summary task can change shared data.** Recovery: downgrade to the narrowest scope that still does the job, or disconnect and reconnect read-only.
- **Revoking access in the agent leaves the grant alive in the provider's own settings.** Recovery: revoke on both sides and confirm in the provider's security page that the grant is gone.
- **A new integration is connected to solve one task and then forgotten with broad scope.** Recovery: log it in your connection register with a review date the day it is connected.

## Verification checklist

- [ ] The evidence this skill promises actually exists: a revocation register with provider, date, and verification check.
- [ ] The middle step was really done, not skipped: "revoke each grant at the provider, not only inside the closed service".
- [ ] The connection register matches the provider-side grants, one for one.
- [ ] Each remaining connection's scope is the narrowest that does its job.
- [ ] Revoked grants no longer appear in the provider's security settings.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Connect one account at a time, read-only first; write scope is earned by a named task, not granted by default.
- Passwords and one-time codes are never typed into chat to 'help' a connection along.
- Anything you stop using is disconnected, not merely ignored.
- Ollie-specific boundary: Ollie is closed — it shut down effective 2026-11-06 — so this skill is historical/migration reference only and must never be run as a live Ollie procedure or depend on the old text thread answering. Post-shutdown data-deletion timing and export format beyond the promised text export are NOT VERIFIED; treat any surviving family data as sensitive and keep it under household control (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

This skill sits on documented Ollie capability: (historical) email monitoring, summaries, deadline/action alerts and draft replies for approval; and (historical) calendar event creation from texts, photos/flyers, PDFs and forwarded information (see [capabilities](../../capabilities.md)). The safety rules above follow [Ollie safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Ollie sources.
