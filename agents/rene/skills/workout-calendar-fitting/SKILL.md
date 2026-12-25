---
name: workout-calendar-fitting
description: "Workout Calendar Fitting skill."
---

# Workout Calendar Fitting

[Rene overview](../../README.md) | [Skills](../README.md)

Find realistic workout slots between fixed calendar commitments, treating exercise as a movable block that yields to meetings but not to vague intentions.

Because Rene drafts and suggests before sensitive sends or changes, the approval step below is part of the method, not an afterthought.

> **Health limit.** This page is general scheduling information only. It is not medical advice, diagnosis, or treatment, and Rene is not a substitute for a qualified health professional. For symptoms, emergencies, or personal health decisions, contact a professional or emergency services directly.

## When to use it

Use this for the following job: Find realistic workout slots between fixed calendar commitments, treating exercise as a movable block that yields to meetings but not to vague intentions. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Workout:** acceptable exercise windows, fixed commitments that cannot move, minimum useful session length.
- **Calendar:** date window, timezone, minimum gap and buffers.

## Workflow

1. Scan the calendar for gaps that fit the minimum session
2. Rank gaps by clash risk with meals, travel, and meetings
3. Hold the best slot as tentative until confirmed
4. Set one reminder tied to departure or preparation, not start time
5. Read availability with buffers applied, not raw gaps
6. Label every time with its timezone
7. Flag tentative and recurring items separately
8. Offer concrete slots rather than open-ended availability

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Booking exercise into gaps that only exist on paper because travel and changing time were ignored.
- Quoting free time that vanishes once travel and transition buffers are added.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

The chosen slot, its fallback slot, and what it displaced. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Workout Calendar Fitting: Find realistic workout slots between fixed calendar commitments, treating exercise as a movable block that yields to meetings but not to vague intentions. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a day that looks free in the calendar but is actually full of preparation and travel between commitments. The job: Find realistic workout slots between fixed calendar commitments, treating exercise as a movable block that yields to meetings but not to vague intentions.

- **Input — Acceptable exercise windows:** the next 14 days only, then review.
- **Input — Fixed commitments that cannot move:** the current, dated version from Marina Dental, not last month's copy.
- **Input — Minimum useful session length:** three 40-minute sessions, mornings preferred, none after 20:00.
- **Input — Date window:** the next 14 days only, then review (for date window specifically, re-checked at run time).

Run: Rene works the method in order — scan the calendar for gaps that fit the minimum session; then rank gaps by clash risk with meals, travel, and meetings; then hold the best slot as tentative until confirmed. The remaining steps (5 more) run only after that checkpoint.

Output (evidence of done): the chosen slot, its fallback slot, and what it displaced. In this scenario that arrives as the final shape of the day/week as a list, with conflicts and buffers named, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Scan the calendar for gaps that fit the minimum session" goes wrong in that the scheduling step creates a plan that fits the calendar but not reality — travel, preparation or another person's constraint was never in the data. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of workout calendar fitting.
- **Failure:** Booking exercise into gaps that only exist on paper because travel and changing time were ignored. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for workout calendar fitting, against acceptable exercise windows.
- **Failure:** Buffers for travel and preparation are treated as free time and get booked over. **Recovery:** mark buffers as busy blocks with their purpose named, so they survive later scheduling passes; here that means pausing workout calendar fitting and confirming acceptable exercise windows with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: the chosen slot, its fallback slot, and what it displaced.
- [ ] Inputs actually used were the ones named (acceptable exercise windows; fixed commitments that cannot move; minimum useful session length) — nothing extra was pulled in.
- [ ] Check that reminders exist and fire before, not at, the moment action is needed (for workout calendar fitting, against acceptable exercise windows).
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for workout calendar fitting, against acceptable exercise windows).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in workout calendar fitting are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named — in workout calendar fitting this protects the chosen slot, its fallback slot, and what it displaced.
- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict.
- Declines and reschedules carry an alternative or a clear no — never a silent disappearance.
- Skill-specific boundary for workout calendar fitting: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Documented basis: Apple Health categories you choose to share (sleep, steps, workouts, heart rate) (see [Rene capabilities](../../capabilities.md)), bounded by this rule in [Rene safety and privacy](../../safety-and-privacy.md): least privilege applied to health data — one Apple Health category at a time, minimised before anything is shared.

NOT VERIFIED: terms describe Rene as new/experimental; features may change or be removed, and the full current feature set is NOT VERIFIED. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
