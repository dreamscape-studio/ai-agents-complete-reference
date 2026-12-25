---
name: clinic-schedule-audit
description: Audit an appointment schedule for gaps and double-bookings. Use with Simular Sai when this work recurs across apps or has no API.
---

# Clinic schedule audit

[Simular Sai overview](../../README.md) | [skills index](../README.md) | [Repository home](../../../../README.md)

> Unofficial, checked 2026-12-25. A reusable Skill text to adapt and upload under Abilities → Skills; not a Simular-published skill.

## When to use
Audit an appointment schedule for gaps and double-bookings.

## Machine and trust zone
Run it on your own Mac via BYOD when local files or Mac-only software are involved, accepting the machine must stay awake with the Sai Agent running. Keep this Skill's accounts on that machine only.

## Skill instructions (adapt, then upload)
1. Read the named schedule view.
2. List double-bookings, unconfirmed appointments and idle gaps.
3. Draft reminder messages unsent.
4. Move no appointments.

## Approval boundary
Record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.

## Evidence and review
Unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. Spot-check the first three runs in Completed Tasks before trusting the cadence.

## Worked example

Illustrative scenario (invented details): a day that looks free in the calendar but is actually full of preparation and travel between commitments. The job: Audit an appointment schedule for gaps and double-bookings.

- **Input — Source named in the skill instructions:** "Read the named schedule view" — that inbox/folder/system only, nothing adjacent.
- **Input — Machine and trust zone:** the cloud machine named for this job, with only this Skill's accounts signed in.
- **Input — Approval boundary:** record-changing or outbound steps pause in Sai Needs You with exact records shown.

Run: Simular Sai works the method in order — read the named schedule view; then list double-bookings, unconfirmed appointments and idle gaps; then draft reminder messages unsent. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates. In this scenario that arrives as a diff of what moved, what was declined and what still needs confirmation, dated and checkable against the source in under a minute.

Boundary in play: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Read the named schedule view" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of clinic schedule audit.
- **Failure:** A new commitment is added over an existing one because a second calendar was not checked. **Recovery:** name every calendar in scope in the brief and require conflicts to be reported, not silently resolved; here that means pausing clinic schedule audit and confirming source named in the skill instructions with the owner before continuing.
- **Failure:** A recurring event is edited for one occurrence and the change propagates to the whole series. **Recovery:** state 'this occurrence only' or 'the series' explicitly and verify the next two occurrences afterwards; in clinic schedule audit specifically, compare the result with the evidence expected (unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates.
- [ ] Inputs actually used were the ones named (source named in the skill instructions; machine and trust zone; approval boundary) — nothing extra was pulled in.
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for clinic schedule audit, against source named in the skill instructions).
- [ ] Confirm invitees, timezone and location on anything newly created or moved (for clinic schedule audit, against source named in the skill instructions).
- [ ] Boundary held: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.
- [ ] Uncertain, skipped or guessed items in clinic schedule audit are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Declines and reschedules carry an alternative or a clear no — never a silent disappearance — in clinic schedule audit this protects unverified items are marked as such in the output; Sai queues blockers instead of guessing owners, amounts or dates.
- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict.
- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named.
- Skill-specific boundary for clinic schedule audit: record-changing steps pause for approval with the exact records and amounts shown; read-only steps proceed.

## Capability grounding and NOT VERIFIED

Documented basis: whole-desktop GUI work — browsers, desktop apps, file systems and terminals, with software that has no API as the headline case (see [Simular Sai capabilities](../../capabilities.md)), bounded by this rule in [Simular Sai safety and privacy](../../safety-and-privacy.md): regulated data needs Enterprise terms, a DPA and retention answers first — marketing claims are not compliance evidence (NOT VERIFIED for lower plans).

NOT VERIFIED: the full one-click Tools catalogue was NOT VERIFIED from the pages checked. Confirm the relevant entitlement, limit or behaviour in your own Simular Sai account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Failure behaviour
If a screen, login or field does not match this Skill, stop that item, screenshot the state in VM View, and queue the exact blocker in Sai Needs You. Never improvise a recipient, amount or destination.
