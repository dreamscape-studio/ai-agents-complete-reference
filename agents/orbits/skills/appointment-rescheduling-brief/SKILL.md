---
name: appointment-rescheduling-brief
description: "Appointment Rescheduling Brief skill."
---

# Appointment Rescheduling Brief — Orbits skill

[Orbits overview](../../README.md) | [Skills index](../README.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Orbits, Bit, or Nemus AI, Inc. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Original wording under the repository MIT licence; no vendor text is copied.

## Purpose

Use Orbits (assistant: Bit) for preparing an appointment change with constraints and fallbacks. Documented basis: announced appointment rescheduling. This skill is an original workflow for that capability, not a vendor feature claim beyond the basis stated.

## Inputs to prepare

current appointment, reason, acceptable windows, provider. Add dates with time zones, one named owner, Home or You visibility, and a budget ceiling whenever money or third parties are involved.

## Workflow

1. **State must-not-move constraints** — do this in Orbits/Bit and confirm the result in the app before moving on.
2. **Give ranked alternatives** — do this in Orbits/Bit and confirm the result in the app before moving on.
3. **Require confirmation details** — do this in Orbits/Bit and confirm the result in the app before moving on.
4. **Update calendar only after confirmation** — do this in Orbits/Bit and confirm the result in the app before moving on.

## Output

a moved appointment with evidence. The confirmed item should live in the Orbits app (Home or You), not only in a text thread.

## Guardrail

Scope of rescheduling is NOT VERIFIED; confirm Bit can do this specific change first. Keep explicit approval before spending, booking, messaging outsiders or changing another member's commitments. Anything about scope beyond the documented basis is NOT VERIFIED.

## Ready-to-copy prompt

```text
Bit, reschedule [appointment] within [windows], avoiding [constraints]. Confirm with me before committing.
```

## Review

- Did Bit create or propose exactly what was asked, with right date, owner and visibility?
- What evidence proves completion (confirmation, quote, total, history entry)?
- What correction should be recorded so the next run is better?

## Worked example

Illustrative run (values invented for this example). Maya asks Orbits (Bit) to handle preparing an appointment change with constraints and fallbacks, supplying current appointment, reason, acceptable windows, provider. Concretely that means the week of 2027-05-20, your working hours and time zone, fixed commitments that cannot move, and preparation time needed before each event. The agent works read-only/draft-only first and returns a day-by-day plan with conflicts flagged, prep blocks placed, travel/buffer time included, and proposed moves listed for your approval rather than applied silently. Mid-run, the step "Give ranked alternatives — do this in Orbits/Bit and confirm the result in the app before moving on" is where Maya checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with a moved appointment with evidence, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Then re-check the promised evidence (a moved appointment with evidence) before closing the run.
- **A recurring event's exception (holiday, one-off move) is treated as the rule, creating a phantom conflict.** Recovery: check the single occurrence against the series, label exceptions explicitly, and re-issue the plan. Record the correction against this skill's inputs (current appointment, reason, acceptable windows, provider) so the next run starts clean.
- **Time-zone conversion shifts a meeting by an hour after a DST change or a trip.** Recovery: show both zones for every cross-zone event and confirm the organiser's zone before moving anything. Re-run only the affected part of preparing an appointment change with constraints and fallbacks, not the whole task, and compare against the first result.
- **Two events overlap only because travel time was ignored, so the day is impossible as drawn.** Recovery: add realistic buffers, mark the day infeasible, and propose which event moves instead of silently double-booking. Note it in the run log beside a moved appointment with evidence, with the date it was caught.
- **Known limit bites: Keep explicit approval before spending, booking, messaging outsiders or changing another member's commitments.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — a moved appointment with evidence — checked against the source records, not the agent's summary.
- [ ] Every conflict shown is real (same time, same person) and every proposed move names who is affected.
- [ ] All times carry a time zone, and prep/travel buffers appear as their own blocks.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Inviting, declining or moving events that affect other people waits for your approval; your own private blocks may be drafted freely (in this skill: current appointment, reason, acceptable windows, provider).
- Private event titles/details are not copied into shared calendars or briefs beyond free/busy unless you say so — applied here to preparing an appointment change with constraints and fallbacks.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in preparing an appointment change with constraints and fallbacks; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Orbits (Bit) capability: the shared Home calendar (Apple/Google/Outlook sync, conflict detection, member assignment) beside private You events (see [capabilities](../../capabilities.md)). Its safety posture follows the household rules in [safety and privacy](../../safety-and-privacy.md): start private in You for health/money/surprises, approve proposals manually until Bit's error pattern in your household is known, and never put passwords, full card numbers, government IDs or alarm codes in chat or shared records. Anything beyond that documented basis for this skill — in particular the claimed end-to-end credential mechanism, independent security audit, breach history, data residency and exact retention periods — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
