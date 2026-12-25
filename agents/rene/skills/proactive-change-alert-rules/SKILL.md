---
name: proactive-change-alert-rules
description: "Proactive Change Alert Rules skill."
---

# Proactive Change Alert Rules

[Rene overview](../../README.md) | [Skills](../README.md)

Define exactly which changes Rene may surface unprompted (calendar moves, travel changes, missed follow-ups) and which must wait for the weekly review.

Keep the thread self-contained: state the goal, the constraints, and what evidence proves it is done, in the same conversation.

## When to use it

Use this for the following job: Define exactly which changes Rene may surface unprompted (calendar moves, travel changes, missed follow-ups) and which must wait for the weekly review. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Travel:** new arrival or departure time, items anchored to the old time, people affected by the change.
- **Calendar:** date window, timezone, minimum gap and buffers.

## Workflow

1. Freeze the old plan and mark every anchored item
2. Cascade the change through reminders and follow-ups
3. Apply the move/drop/shorten priority order
4. Show the diff and wait for approval before anyone is told
5. Read availability with buffers applied, not raw gaps
6. Label every time with its timezone
7. Flag tentative and recurring items separately
8. Offer concrete slots rather than open-ended availability

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Updating the calendar entry but not the reminders and messages that depended on it.
- Quoting free time that vanishes once travel and transition buffers are added.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

A before/after diff listing every moved, dropped, or shortened item. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Proactive Change Alert Rules: Define exactly which changes Rene may surface unprompted (calendar moves, travel changes, missed follow-ups) and which must wait for the weekly review. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a day that looks free in the calendar but is actually full of preparation and travel between commitments. The job: Define exactly which changes Rene may surface unprompted (calendar moves, travel changes, missed follow-ups) and which must wait for the weekly review.

- **Input — New arrival or departure time:** the current, dated version from Fernwood Clinic, not last month's copy.
- **Input — Items anchored to the old time:** the narrow version covering Sam Okafor's items only, widened later if it works.
- **Input — People affected by the change:** Omar Haddad at Northwind Studio, reached through the address/number already on file.
- **Input — Date window:** the next 14 days only, then review.

Run: Rene works the method in order — freeze the old plan and mark every anchored item; then cascade the change through reminders and follow-ups; then apply the move/drop/shorten priority order. The remaining steps (5 more) run only after that checkpoint.

Output (evidence of done): a before/after diff listing every moved, dropped, or shortened item. In this scenario that arrives as the final shape of the day/week as a list, with conflicts and buffers named, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Freeze the old plan and mark every anchored item" goes wrong in that the scheduling step creates a plan that fits the calendar but not reality — travel, preparation or another person's constraint was never in the data. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of proactive change alert rules.
- **Failure:** Updating the calendar entry but not the reminders and messages that depended on it. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for proactive change alert rules, against new arrival or departure time.
- **Failure:** Buffers for travel and preparation are treated as free time and get booked over. **Recovery:** mark buffers as busy blocks with their purpose named, so they survive later scheduling passes; here that means pausing proactive change alert rules and confirming new arrival or departure time with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: a before/after diff listing every moved, dropped, or shortened item.
- [ ] Inputs actually used were the ones named (new arrival or departure time; items anchored to the old time; people affected by the change) — nothing extra was pulled in.
- [ ] Confirm invitees, timezone and location on anything newly created or moved (for proactive change alert rules, against new arrival or departure time).
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for proactive change alert rules, against new arrival or departure time).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in proactive change alert rules are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named — in proactive change alert rules this protects a before/after diff listing every moved, dropped, or shortened item.
- Declines and reschedules carry an alternative or a clear no — never a silent disappearance.
- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict.
- Skill-specific boundary for proactive change alert rules: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Documented basis: calendar availability checks and adding agreed plans (see [Rene capabilities](../../capabilities.md)), bounded by this rule in [Rene safety and privacy](../../safety-and-privacy.md): approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes.

NOT VERIFIED: terms describe Rene as new/experimental; features may change or be removed, and the full current feature set is NOT VERIFIED. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
