---
name: shared-calendar-hygiene
description: "Shared Calendar Hygiene skill."
---

# Shared calendar hygiene

[Ohai overview](../../README.md) | [Skills index](../README.md)

> Original community material for Ohai, the household/family assistant with a shared Circle, synced calendars, extracted school/sports updates, morning summaries, assigned to-dos, and meal/grocery help. Checked against the reference pages in this section (2026-12-25). Anything not documented there is marked NOT VERIFIED; paying bills and booking appointments are NOT VERIFIED, so this material treats them as reminders and preparation only.

## When to use this skill
The family calendar has duplicates and mystery events. This is a household-coordination skill: it uses Ohai's documented strengths (synced calendars, forwarded school/sports updates, shared Circle tasks and reminders, morning summaries, meal and grocery lists) and keeps final approvals, payments and sending with a human.

## Inputs to gather first
- Connected Google, Apple or Outlook calendars
- Circle members

## Workflow
1. Merge duplicate events and keep the version with location and owner
2. give every event a who, where and bring-what
3. colour or label by person consistently
4. archive last term's recurring events instead of letting them roll on

## Ask Ohai
```text
Help me with: shared calendar hygiene. Use only the details I give you here and what is already on our shared calendar. Show me the plan first, name an owner for every item, and flag anything with a missing date, time or person instead of guessing. Do not pay, book or send anything; those steps stay with me.
```

## Output that counts as done
A deduplicated calendar where every event has an owner. It should be visible to the right Circle members, carry a date or deadline where one exists, and be checkable in under a minute against the source (newsletter, timetable, receipt or message).

## Common failure
Deleting a duplicate that was actually the other child's separate event.

## Review after first use
- Did the morning summary surface this at the right moment, or too late to act?
- Did anyone duplicate work because claiming the task was unclear?
- What detail was missing that forced a follow-up question? Add it to the inputs next time.

## Worked example

Scenario: three connected services where one was linked months ago for a single task and never reviewed since. The job is shared calendar hygiene. Hand Ohai the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- Connected Google, Apple or Outlook calendars — complete, including the awkward exceptions
- Circle members — the actual item for this run, not the category name
- Plus, stated up front: the current connection list, what each connection can read versus write, and which are still used weekly.

Request: "Shared calendar hygiene. Constraints: the current connection list, what each connection can read versus write, and which are still used weekly. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: A deduplicated calendar where every event has an owner, produced for the Friday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — deleting a duplicate that was actually the other child's separate event.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **A connection granted for reading quietly carries write or send scope, so a summary task can change shared data.** Recovery: downgrade to the narrowest scope that still does the job, or disconnect and reconnect read-only.
- **Revoking access in the agent leaves the grant alive in the provider's own settings.** Recovery: revoke on both sides and confirm in the provider's security page that the grant is gone.
- **A new integration is connected to solve one task and then forgotten with broad scope.** Recovery: log it in your connection register with a review date the day it is connected.

## Verification checklist

- [ ] The evidence this skill promises actually exists: a deduplicated calendar where every event has an owner.
- [ ] The middle step was really done, not skipped: "colour or label by person consistently".
- [ ] The connection register matches the provider-side grants, one for one.
- [ ] Each remaining connection's scope is the narrowest that does its job.
- [ ] Revoked grants no longer appear in the provider's security settings.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Connect one account at a time, read-only first; write scope is earned by a named task, not granted by default.
- Passwords and one-time codes are never typed into chat to 'help' a connection along.
- Anything you stop using is disconnected, not merely ignored.
- Ohai-specific boundary: anything placed in the shared Circle is visible to its members, so decide audience before content, especially for children's details. Shared calendars and family task coordination are Premium features, and booking appointments or paying bills are NOT VERIFIED as current capabilities — this skill treats them as reminders and preparation, with the transaction done by a human (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

This skill sits on documented Ohai capability: connecting and syncing Google, Apple and Outlook calendars with conflict and reminder surfacing; and shared household calendars, assigned to-dos, shared reminders and prep/packing lists (Premium) (see [capabilities](../../capabilities.md)). The safety rules above follow [Ohai safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Ohai sources.
