---
name: health-data-sharing-minimisation
description: "Health Data Sharing Minimisation skill."
---

# Health Data Sharing Minimisation

[Rene overview](../../README.md) | [Skills](../README.md)

Share the least health information possible in any plan or message: scheduling conclusions without underlying sleep or heart-rate detail.

This uses Rene's documented surface: connected calendar, chosen Apple Health categories, and email, notes, reminders, travel changes, and follow-ups per its FAQ.

> **Health limit.** This page is general scheduling information only. It is not medical advice, diagnosis, or treatment, and Rene is not a substitute for a qualified health professional. For symptoms, emergencies, or personal health decisions, contact a professional or emergency services directly.

## When to use it

Use this for the following job: Share the least health information possible in any plan or message: scheduling conclusions without underlying sleep or heart-rate detail. Skip it for emergencies and for anything needing professional advice; Rene is a planning and drafting agent, not an emergency or medical service.

## Inputs to give Rene

- **Sleep:** target wake time, latest acceptable wind-down start, which evenings are exceptions.
- **Health:** categories shared, purpose per category, review date.

## Workflow

1. Work backwards from the wake time to a wind-down start
2. List evening items that cross that line
3. Move, shorten, or explicitly accept each crossing
4. Confirm the final evening shape before reminders are set
5. Share the minimum categories for the stated purpose
6. Record purpose and review date per category
7. Use scheduling conclusions, not raw detail, in messages
8. Revoke categories that stop earning their place

## Approval gate

Anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. Read-only summaries and drafts may proceed alone.

## Pitfalls

- Treating the sleep window as elastic whenever the evening gets busy; decide exceptions in advance, not at 23:30.
- Sharing every category because setup offered it, long after the purpose changed.
- Accepting a summary as evidence; check the calendar, thread, or confirmation yourself.

## Evidence of done

The agreed wind-down start and the list of items moved to protect it. If Rene cannot produce that, the task is not done, however confident the summary sounds.

## Example request

```text
Health Data Sharing Minimisation: Share the least health information possible in any plan or message: scheduling conclusions without underlying sleep or heart-rate detail. Show me the result as a short diff or list, flag anything uncertain, and wait for my approval before sending or scheduling anything.
```

## Worked example

Illustrative scenario (invented details): fitting three workouts around a calendar that already has two immovable evening events. The job: Share the least health information possible in any plan or message: scheduling conclusions without underlying sleep or heart-rate detail.

- **Input — Target wake time:** 06:45, including weekends unless an exception is named.
- **Input — Latest acceptable wind-down start:** 22:30 at the latest; screens and work stop then.
- **Input — Which evenings are exceptions:** Friday evening only; every other evening keeps the window.
- **Input — Categories shared:** as written in the brief, with anything missing flagged rather than assumed.

Run: Rene works the method in order — work backwards from the wake time to a wind-down start; then list evening items that cross that line; then move, shorten, or explicitly accept each crossing. The remaining steps (5 more) run only after that checkpoint.

Output (evidence of done): the agreed wind-down start and the list of items moved to protect it. In this scenario that arrives as the agreed evening/day shape with the protected window and moved items listed, dated and checkable against the source in under a minute.

Boundary in play: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Confirm the final evening shape before reminders are set" goes wrong in that the message/reminder step fires at the wrong time, to the wrong audience, or after the situation has already changed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of health data sharing minimisation.
- **Failure:** Treating the sleep window as elastic whenever the evening gets busy; decide exceptions in advance, not at 23:30. **Recovery:** name the exception or limit in the brief before the run, and check the evidence against the source afterwards — for health data sharing minimisation, against target wake time.
- **Failure:** Health data is read more broadly than the category the user chose to share. **Recovery:** share one category at a time, confirm what the agent can see, and revoke categories that stop being useful; in health data sharing minimisation specifically, compare the result with the evidence expected (the agreed wind-down start and the list of items moved to protect it) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: the agreed wind-down start and the list of items moved to protect it.
- [ ] Inputs actually used were the ones named (target wake time; latest acceptable wind-down start; which evenings are exceptions) — nothing extra was pulled in.
- [ ] Confirm exactly which health categories are shared, in the source app's own settings (for health data sharing minimisation, against target wake time).
- [ ] Check the final plan protects the agreed sleep/rest window on paper, evening by evening (for health data sharing minimisation, against target wake time).
- [ ] Boundary held: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.
- [ ] Uncertain, skipped or guessed items in health data sharing minimisation are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Health details never appear in messages to employers, family or groups unless you wrote them there yourself — in health data sharing minimisation this protects the agreed wind-down start and the list of items moved to protect it.
- Health categories are shared one at a time with explicit consent, and minimised before anything is shared with other people.
- This is scheduling and planning support only — not medical advice, diagnosis or treatment; emergencies go to emergency services directly.
- Skill-specific boundary for health data sharing minimisation: anything that sends a message in your name, writes to the calendar, or changes a plan for other people waits for your explicit yes.

## Capability grounding and NOT VERIFIED

Documented basis: Apple Health categories you choose to share (sleep, steps, workouts, heart rate) (see [Rene capabilities](../../capabilities.md)), bounded by this rule in [Rene safety and privacy](../../safety-and-privacy.md): least privilege applied to health data — one Apple Health category at a time, minimised before anything is shared.

NOT VERIFIED: outputs can be incomplete or inaccurate and are not a substitute for medical, legal, financial, safety or emergency advice. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

---
Original writing for this unofficial reference under the repository MIT licence. Not affiliated with Rene or its maker; official sources win on conflict. Checked 2026-12-25.
