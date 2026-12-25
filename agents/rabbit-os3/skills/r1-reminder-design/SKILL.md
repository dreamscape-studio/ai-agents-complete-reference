---
name: rabbit-os3-r1-reminder-design
description: R1 reminder design for rabbit OS3 — use when you set alarms, timers or reminders on the r1.
---

# rabbit OS3 skill — R1 reminder design

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when you set alarms, timers or reminders on the r1.

## Procedure

1. Phrase each reminder with action, place and deadline
2. Test one harmless reminder end to end
3. Review weekly for stale reminders

## Boundary

A reminder is not proof the underlying task was done.

## Evidence of done

Reminder list with action, place and deadline for each.

## Worked example

Illustrative scenario (invented details): a week with two recurring meetings, a deadline on Thursday and a family commitment that cannot move. The job: You set alarms, timers or reminders on the r1.

- **Input — Connected computer for r1 reminder design:** the work laptop only; the home desktop and any shared machine stay out of scope.
- **Input — Starting point named in the procedure:** "Phrase each reminder with action, place and deadline" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — phrase each reminder with action, place and deadline; then test one harmless reminder end to end; then review weekly for stale reminders.

Output (evidence of done): reminder list with action, place and deadline for each. In this scenario that arrives as a diff of what moved, what was declined and what still needs confirmation, dated and checkable against the source in under a minute.

Boundary in play: a reminder is not proof the underlying task was done. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Phrase each reminder with action, place and deadline" goes wrong in that the message/reminder step fires at the wrong time, to the wrong audience, or after the situation has already changed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of r1 reminder design.
- **Failure:** A deadline is tracked as a date with no time or timezone, so the reminder fires after the real cutoff. **Recovery:** record deadlines with time and timezone, and set the reminder backwards from the cutoff, not forwards from today; for r1 reminder design, re-check connected computer for r1 reminder design against the source before re-running.
- **Failure:** A new commitment is added over an existing one because a second calendar was not checked. **Recovery:** name every calendar in scope in the brief and require conflicts to be reported, not silently resolved; in r1 reminder design specifically, compare the result with the evidence expected (reminder list with action, place and deadline for each) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: reminder list with action, place and deadline for each.
- [ ] Inputs actually used were the ones named (connected computer for r1 reminder design; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for r1 reminder design, against connected computer for r1 reminder design).
- [ ] Confirm invitees, timezone and location on anything newly created or moved (for r1 reminder design, against connected computer for r1 reminder design).
- [ ] Boundary held: a reminder is not proof the underlying task was done.
- [ ] Uncertain, skipped or guessed items in r1 reminder design are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict — in r1 reminder design this protects reminder list with action, place and deadline for each.
- Declines and reschedules carry an alternative or a clear no — never a silent disappearance.
- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named.
- Skill-specific boundary for r1 reminder design: a reminder is not proof the underlying task was done.

## Capability grounding and NOT VERIFIED

Grounding: [rabbit OS3 capabilities](../../capabilities.md) documents creating small native r1 programs/apps/games by describing or sketching them, previewed via r1 studio, plus image understanding/editing and r1 journal/alarms/reminders; [rabbit OS3 safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: the hybrid cloud design means chats, memory and task content pass through rabbit/model providers even when execution is local. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
