---
name: self-reported-energy-ordering
description: "Self Reported Energy Ordering skill."
---

# Self-Reported Energy Task Ordering

[Rene overview](../../README.md) | [Skills](../README.md)

Order the day's tasks using the user's own reported energy pattern, explicitly not inferred from health data or presented as a health assessment.

Keep the thread self-contained: state the goal, the constraints, and what evidence proves it is done, in the same conversation.

> **Health limit.** This page is general scheduling information only. It is not medical advice, diagnosis, or treatment, and Rene is not a substitute for a qualified health professional. For symptoms, emergencies, or personal health decisions, contact a professional or emergency services directly.

## When to use it

Use this for the following job: Order the day's tasks using the user's own reported energy pattern, explicitly not inferred from health data or presented as a health assessment. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Health:** categories shared, purpose per category, review date.

## Workflow

1. Share the minimum categories for the stated purpose
2. Record purpose and review date per category
3. Use scheduling conclusions, not raw detail, in messages
4. Revoke categories that stop earning their place

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Sharing every category because setup offered it, long after the purpose changed.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

A consent register entry with purpose and review date. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Self-Reported Energy Task Ordering: Order the day's tasks using the user's own reported energy pattern, explicitly not inferred from health data or presented as a health assessment. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): a week where late meetings keep eating the evening, and tomorrow starts with an early commitment. The job: Order the day's tasks using the user's own reported energy pattern, explicitly not inferred from health data or presented as a health assessment.

- **Input — Categories shared:** the current, dated version from Fernwood Clinic, not last month's copy.
- **Input — Purpose per category:** the current, dated version from Kite Logistics, not last month's copy.
- **Input — Review date:** weekdays at 08:30, silent at weekends.

Run: Rene works the method in order — share the minimum categories for the stated purpose; then record purpose and review date per category; then use scheduling conclusions, not raw detail, in messages. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): a consent register entry with purpose and review date. In this scenario that arrives as a plan showing sessions, rest and exceptions, with no medical claims attached, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Share the minimum categories for the stated purpose" goes wrong in that the access step grants or copies more than the task needs, and the excess is invisible until reviewed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of self-reported energy task ordering.
- **Failure:** Sharing every category because setup offered it, long after the purpose changed. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for self-reported energy task ordering, against categories shared.
- **Failure:** A scheduling suggestion drifts into medical advice about symptoms, heart rate or training load. **Recovery:** keep the agent to scheduling and logistics; symptoms or health decisions go to a qualified professional; for self-reported energy task ordering, re-check categories shared against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: a consent register entry with purpose and review date.
- [ ] Inputs actually used were the ones named (categories shared; purpose per category; review date) — nothing extra was pulled in.
- [ ] Confirm exactly which health categories are shared, in the source app's own settings (for self-reported energy task ordering, against categories shared).
- [ ] Verify reminders support the plan without nagging past the point you set (for self-reported energy task ordering, against categories shared).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in self-reported energy task ordering are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Health categories are shared one at a time with explicit consent, and minimised before anything is shared with other people — in self-reported energy task ordering this protects a consent register entry with purpose and review date.
- Health details never appear in messages to employers, family or groups unless you wrote them there yourself.
- This is scheduling and planning support only — not medical advice, diagnosis or treatment; emergencies go to emergency services directly.
- Skill-specific boundary for self-reported energy task ordering: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

This skill relies on Apple Health categories you choose to share (sleep, steps, workouts, heart rate), as documented in [Rene capabilities](../../capabilities.md). The governing rule from [Rene safety and privacy](../../safety-and-privacy.md) is: least privilege applied to health data — one Apple Health category at a time, minimised before anything is shared.

NOT VERIFIED: outputs can be incomplete or inaccurate and are not a substitute for medical, legal, financial, safety or emergency advice. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
