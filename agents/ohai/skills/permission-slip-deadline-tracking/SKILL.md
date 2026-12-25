---
name: permission-slip-deadline-tracking
description: "Permission Slip Deadline Tracking skill."
---

# Permission slip deadline tracking

[Ohai overview](../../README.md) | [Skills index](../README.md)

> Original community material for Ohai, the household/family assistant with a shared Circle, synced calendars, extracted school/sports updates, morning summaries, assigned to-dos, and meal/grocery help. Checked against the reference pages in this section (2026-12-25). Anything not documented there is marked NOT VERIFIED; paying bills and booking appointments are NOT VERIFIED, so this material treats them as reminders and preparation only.

## When to use this skill
A trip or activity needs a signed slip. This is a household-coordination skill: it uses Ohai's documented strengths (synced calendars, forwarded school/sports updates, shared Circle tasks and reminders, morning summaries, meal and grocery lists) and keeps final approvals, payments and sending with a human.

## Inputs to gather first
- Slip photo or forwarded email
- return deadline
- any fee and what the child must bring

## Workflow
1. Record deadline minus a two-day buffer as the real target
2. add a prep task for money, kit and signature as separate checkboxes
3. put the return reminder on the adult who does school drop-off, not the whole Circle
4. confirm closure only when the slip is physically in the school bag

## Ask Ohai
```text
Help me with: permission slip deadline tracking. Use only the details I give you here and what is already on our shared calendar. Show me the plan first, name an owner for every item, and flag anything with a missing date, time or person instead of guessing. Do not pay, book or send anything; those steps stay with me.
```

## Output that counts as done
One task chain: sign, pay if needed, pack, return, with a named owner. It should be visible to the right Circle members, carry a date or deadline where one exists, and be checkable in under a minute against the source (newsletter, timetable, receipt or message).

## Common failure
Marking done when signed but still sitting on the kitchen counter.

## Review after first use
- Did the morning summary surface this at the right moment, or too late to act?
- Did anyone duplicate work because claiming the task was unclear?
- What detail was missing that forced a follow-up question? Add it to the inputs next time.

## Worked example

Scenario: three connected services where one was linked months ago for a single task and never reviewed since. The job is permission slip deadline tracking. Hand Ohai the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- Slip photo or forwarded email — named concretely, with dates or versions where they exist
- Return deadline — as it stands today, checked before sending
- Any fee and what the child must bring — complete, including the awkward exceptions
- Plus, stated up front: the current connection list, what each connection can read versus write, and which are still used weekly.

Request: "Permission slip deadline tracking. Constraints: the current connection list, what each connection can read versus write, and which are still used weekly. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: One task chain: sign, pay if needed, pack, return, with a named owner, produced for the Monday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — marking done when signed but still sitting on the kitchen counter.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **A connection granted for reading quietly carries write or send scope, so a summary task can change shared data.** Recovery: downgrade to the narrowest scope that still does the job, or disconnect and reconnect read-only.
- **Revoking access in the agent leaves the grant alive in the provider's own settings.** Recovery: revoke on both sides and confirm in the provider's security page that the grant is gone.
- **A new integration is connected to solve one task and then forgotten with broad scope.** Recovery: log it in your connection register with a review date the day it is connected.

## Verification checklist

- [ ] The evidence this skill promises actually exists: one task chain: sign, pay if needed, pack, return, with a named owner.
- [ ] The middle step was really done, not skipped: "put the return reminder on the adult who does school drop-off, not the whole Circle".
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

This skill sits on documented Ohai capability: extracting events, tasks and reminders from texts, forwarded email, screenshots, PDFs and photos, including school/sports updates (see [capabilities](../../capabilities.md)). The safety rules above follow [Ohai safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Ohai sources.
