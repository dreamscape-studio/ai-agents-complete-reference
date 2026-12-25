---
name: deadline-backward-planning
description: "Deadline Backward Planning skill."
---

# Deadline Backward Planning

[Rene overview](../../README.md) | [Skills](../README.md)

Plan backwards from a hard deadline with milestones, buffer days, and a checkpoint where Rene reports slippage early rather than at the end.

Keep the thread self-contained: state the goal, the constraints, and what evidence proves it is done, in the same conversation.

## When to use it

Use this for the following job: Plan backwards from a hard deadline with milestones, buffer days, and a checkpoint where Rene reports slippage early rather than at the end. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Deadline:** hard deadline, milestones, buffer and checkpoint.

## Workflow

1. Plan backwards from the deadline with buffer days
2. Set a slippage checkpoint well before the end
3. Report slippage at the checkpoint with options
4. Protect the final buffer from new commitments

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Plans with no checkpoint, so slippage is discovered when only panic remains.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

Milestones, checkpoint date, and the early-warning rule. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Deadline Backward Planning: Plan backwards from a hard deadline with milestones, buffer days, and a checkpoint where Rene reports slippage early rather than at the end. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a week with two recurring meetings, a deadline on Thursday and a family commitment that cannot move. The job: Plan backwards from a hard deadline with milestones, buffer days, and a checkpoint where Rene reports slippage early rather than at the end.

- **Input — Hard deadline:** Friday 17:00 Europe/London, hard cutoff.
- **Input — Milestones:** short bullet list, plain language, no jargon, decisions first.
- **Input — Buffer and checkpoint:** no interruptions 09:00–11:00; 30-minute buffers around external meetings.

Run: Rene works the method in order — plan backwards from the deadline with buffer days; then set a slippage checkpoint well before the end; then report slippage at the checkpoint with options. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): milestones, checkpoint date, and the early-warning rule. In this scenario that arrives as the final shape of the day/week as a list, with conflicts and buffers named, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Plan backwards from the deadline with buffer days" goes wrong in that the scheduling step creates a plan that fits the calendar but not reality — travel, preparation or another person's constraint was never in the data. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of deadline backward planning.
- **Failure:** Plans with no checkpoint, so slippage is discovered when only panic remains. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for deadline backward planning, against hard deadline.
- **Failure:** Buffers for travel and preparation are treated as free time and get booked over. **Recovery:** mark buffers as busy blocks with their purpose named, so they survive later scheduling passes; in deadline backward planning specifically, compare the result with the evidence expected (milestones, checkpoint date, and the early-warning rule) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: milestones, checkpoint date, and the early-warning rule.
- [ ] Inputs actually used were the ones named (hard deadline; milestones; buffer and checkpoint) — nothing extra was pulled in.
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for deadline backward planning, against hard deadline).
- [ ] Confirm invitees, timezone and location on anything newly created or moved (for deadline backward planning, against hard deadline).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in deadline backward planning are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named — in deadline backward planning this protects milestones, checkpoint date, and the early-warning rule.
- Declines and reschedules carry an alternative or a clear no — never a silent disappearance.
- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict.
- Skill-specific boundary for deadline backward planning: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Documented basis: calendar availability checks and adding agreed plans (see [Rene capabilities](../../capabilities.md)), bounded by this rule in [Rene safety and privacy](../../safety-and-privacy.md): approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes.

NOT VERIFIED: terms describe Rene as new/experimental; features may change or be removed, and the full current feature set is NOT VERIFIED. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
