---
name: rene-energy-aware-task-ordering
description: "Order flexible tasks by self-reported energy without inferring health states. Use with Rene when this exact situation recurs."
---

# Rene — Energy Aware Task Ordering

> Unofficial community reference, checked 2026-12-25. Not affiliated with Rene or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: texting through Messages, WhatsApp or Telegram; chat and voice requests; connected calendar availability and adding agreed plans; Apple Health categories you choose (sleep, steps, workouts, heart rate); and, per the FAQ, email, notes, reminders, work apps, travel changes and follow-ups, with drafts held for review before sensitive actions. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Order flexible tasks by self-reported energy without inferring health states.

## Inputs to provide

- task list
- energy check-in
- ordering rules

## Steps

1. Collect one daily energy report.
2. Place demanding flexible tasks in high-energy windows.
3. Move light tasks to low windows.
4. Review ordering usefulness monthly.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Ordered task lists. Check it against the source system, not only against Rene's own summary, and keep a copy outside Rene so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Cross-channel continuity of memory and standing rules between Messages, WhatsApp and Telegram is NOT VERIFIED.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): a week where late meetings keep eating the evening, and tomorrow starts with an early commitment. The job: Order flexible tasks by self-reported energy without inferring health states.

- **Input — Task list:** the current list of 14 items, frozen at the start of the run.
- **Input — Energy check-in:** the current, dated version from Kite Logistics, not last month's copy.
- **Input — Ordering rules:** the written rules in the brief; anything ambiguous is queued, not guessed.

Run: Rene works the method in order — collect one daily energy report; then place demanding flexible tasks in high-energy windows; then move light tasks to low windows. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): ordered task lists. In this scenario that arrives as a plan showing sessions, rest and exceptions, with no medical claims attached, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Collect one daily energy report" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of energy aware task ordering.
- **Failure:** A plan treats the sleep or recovery window as elastic and quietly borrows from it every busy evening. **Recovery:** decide exceptions in advance and name them; a crossing that was not pre-agreed gets moved, shortened or explicitly accepted; for energy aware task ordering, re-check task list against the source before re-running.
- **Failure:** Health data is read more broadly than the category the user chose to share. **Recovery:** share one category at a time, confirm what the agent can see, and revoke categories that stop being useful; in energy aware task ordering specifically, compare the result with the evidence expected (ordered task lists) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: ordered task lists.
- [ ] Inputs actually used were the ones named (task list; energy check-in; ordering rules) — nothing extra was pulled in.
- [ ] Check the final plan protects the agreed sleep/rest window on paper, evening by evening (for energy aware task ordering, against task list).
- [ ] Confirm exactly which health categories are shared, in the source app's own settings (for energy aware task ordering, against task list).
- [ ] Boundary held: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account.
- [ ] Uncertain, skipped or guessed items in energy aware task ordering are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- This is scheduling and planning support only — not medical advice, diagnosis or treatment; emergencies go to emergency services directly — in energy aware task ordering this protects ordered task lists.
- Health details never appear in messages to employers, family or groups unless you wrote them there yourself.
- Health categories are shared one at a time with explicit consent, and minimised before anything is shared with other people.
- Skill-specific boundary for energy aware task ordering: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account.

## Capability grounding and NOT VERIFIED

Documented basis: Apple Health categories you choose to share (sleep, steps, workouts, heart rate) (see [Rene capabilities](../../capabilities.md)), bounded by this rule in [Rene safety and privacy](../../safety-and-privacy.md): least privilege applied to health data — one Apple Health category at a time, minimised before anything is shared.

NOT VERIFIED: outputs can be incomplete or inaccurate and are not a substitute for medical, legal, financial, safety or emergency advice. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Rene
- [Rene overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
