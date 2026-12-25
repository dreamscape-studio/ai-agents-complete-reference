---
name: rabbit-os3-meeting-notes-to-tasks
description: Meeting notes to tasks for rabbit OS3 — use when meeting notes or recordings become follow-ups.
---

# rabbit OS3 skill — Meeting notes to tasks

[rabbit OS3 reference](../../README.md) | [Category index](../README.md)

> Unofficial community reference for rabbit OS3, checked 2026-12-25. Original writing under the repository MIT licence. Documented capabilities are vendor claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## When to use

Use this skill when meeting notes or recordings become follow-ups.

## Procedure

1. Extract decisions, owners and deadlines separately
2. Mark anything uncertain as a question
3. Create tasks only for confirmed owners

## Boundary

Do not let a transcript invent commitments people never made.

## Evidence of done

Task list where each item traces to a quoted decision.

## Worked example

Illustrative scenario (invented details): a week with two recurring meetings, a deadline on Thursday and a family commitment that cannot move. The job: Meeting notes or recordings become follow-ups.

- **Input — Connected computer for meeting notes to tasks:** the work laptop only; the home desktop and any shared machine stay out of scope.
- **Input — Starting point named in the procedure:** "Extract decisions, owners and deadlines separately" — read-only inspection first, writes only after approval.
- **Input — Approval gate:** explicit yes per write/delete/install step; a blanket yes at the start does not cover later steps.

Run: rabbit OS3 works the method in order — extract decisions, owners and deadlines separately; then mark anything uncertain as a question; then create tasks only for confirmed owners.

Output (evidence of done): task list where each item traces to a quoted decision. In this scenario that arrives as a diff of what moved, what was declined and what still needs confirmation, dated and checkable against the source in under a minute.

Boundary in play: do not let a transcript invent commitments people never made. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Extract decisions, owners and deadlines separately" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of meeting notes to tasks.
- **Failure:** Buffers for travel and preparation are treated as free time and get booked over. **Recovery:** mark buffers as busy blocks with their purpose named, so they survive later scheduling passes; in meeting notes to tasks specifically, compare the result with the evidence expected (task list where each item traces to a quoted decision) and treat any mismatch as this failure.
- **Failure:** A new commitment is added over an existing one because a second calendar was not checked. **Recovery:** name every calendar in scope in the brief and require conflicts to be reported, not silently resolved; here that means pausing meeting notes to tasks and confirming connected computer for meeting notes to tasks with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: task list where each item traces to a quoted decision.
- [ ] Inputs actually used were the ones named (connected computer for meeting notes to tasks; starting point named in the procedure; approval gate) — nothing extra was pulled in.
- [ ] Check that reminders exist and fire before, not at, the moment action is needed (for meeting notes to tasks, against connected computer for meeting notes to tasks).
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for meeting notes to tasks, against connected computer for meeting notes to tasks).
- [ ] Boundary held: do not let a transcript invent commitments people never made.
- [ ] Uncertain, skipped or guessed items in meeting notes to tasks are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named — in meeting notes to tasks this protects task list where each item traces to a quoted decision.
- Declines and reschedules carry an alternative or a clear no — never a silent disappearance.
- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict.
- Skill-specific boundary for meeting notes to tasks: do not let a transcript invent commitments people never made.

## Capability grounding and NOT VERIFIED

This skill relies on work with local files, software and terminal tools through the rabbit agent on Windows, macOS and Linux, as documented in [rabbit OS3 capabilities](../../capabilities.md). The governing rule from [rabbit OS3 safety and privacy](../../safety-and-privacy.md) is: approval gates — terminal commands, deletion/overwrite, sending, paying and widening a connected computer's access require your explicit yes.

NOT VERIFIED: the official r1 page warns AI output may be inaccurate; do not rely on it for legal, medical, financial or safety decisions. Confirm the relevant entitlement, limit or behaviour in your own rabbit OS3 account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure mode to watch

If OS3 cannot show the evidence above, treat the task as not done: stop, preserve what exists, and re-brief with the machine, folder, approval gate and evidence named explicitly.

---
Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation implied.
