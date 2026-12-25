---
name: rene-recovery-day-planning
description: "Plan recovery days after travel, events, or peak load as deliberately as work days. Use with Rene when this exact situation recurs."
---

# Rene — Recovery Day Planning

> Unofficial community reference, checked 2026-12-25. Not affiliated with Rene or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: texting through Messages, WhatsApp or Telegram; chat and voice requests; connected calendar availability and adding agreed plans; Apple Health categories you choose (sleep, steps, workouts, heart rate); and, per the FAQ, email, notes, reminders, work apps, travel changes and follow-ups, with drafts held for review before sensitive actions. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Plan recovery days after travel, events, or peak load as deliberately as work days.

## Inputs to provide

- peak event
- recovery needs
- commitments to move

## Steps

1. Block recovery before the peak arrives.
2. Draft moves for encroaching commitments.
3. Keep recovery unstructured by default.
4. Review whether it happened.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Recovery day plan. Check it against the source system, not only against Rene's own summary, and keep a copy outside Rene so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Homepage health positioning versus broader FAQ positioning may indicate a pivot; the full current feature set is NOT VERIFIED.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): a day that looks free in the calendar but is actually full of preparation and travel between commitments. The job: Plan recovery days after travel, events, or peak load as deliberately as work days.

- **Input — Peak event:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Recovery needs:** as written in the brief, with anything missing flagged rather than assumed (for recovery needs specifically, re-checked at run time).
- **Input — Commitments to move:** as written in the brief, with anything missing flagged rather than assumed (for commitments to move specifically, re-checked at run time).

Run: Rene works the method in order — block recovery before the peak arrives; then draft moves for encroaching commitments; then keep recovery unstructured by default. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): recovery day plan. In this scenario that arrives as the final shape of the day/week as a list, with conflicts and buffers named, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Draft moves for encroaching commitments" goes wrong in that the drafting step produces fluent text with one wrong fact (name, date, amount) that reads as authoritative. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of recovery day planning.
- **Failure:** A new commitment is added over an existing one because a second calendar was not checked. **Recovery:** name every calendar in scope in the brief and require conflicts to be reported, not silently resolved; for recovery day planning, re-check peak event against the source before re-running.
- **Failure:** A recurring event is edited for one occurrence and the change propagates to the whole series. **Recovery:** state 'this occurrence only' or 'the series' explicitly and verify the next two occurrences afterwards; in recovery day planning specifically, compare the result with the evidence expected (recovery day plan) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: recovery day plan.
- [ ] Inputs actually used were the ones named (peak event; recovery needs; commitments to move) — nothing extra was pulled in.
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for recovery day planning, against peak event).
- [ ] Confirm invitees, timezone and location on anything newly created or moved (for recovery day planning, against peak event).
- [ ] Boundary held: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account.
- [ ] Uncertain, skipped or guessed items in recovery day planning are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named — in recovery day planning this protects recovery day plan.
- Declines and reschedules carry an alternative or a clear no — never a silent disappearance.
- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict.
- Skill-specific boundary for recovery day planning: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account.

## Capability grounding and NOT VERIFIED

This skill relies on Apple Health categories you choose to share (sleep, steps, workouts, heart rate), as documented in [Rene capabilities](../../capabilities.md). The governing rule from [Rene safety and privacy](../../safety-and-privacy.md) is: approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes.

NOT VERIFIED: outputs can be incomplete or inaccurate and are not a substitute for medical, legal, financial, safety or emergency advice. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Rene
- [Rene overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
