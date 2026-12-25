---
name: rene-calendar-load-balancing
description: "Balance weekly calendar load by moving flexible blocks before overload lands. Use with Rene when this exact situation recurs."
---

# Rene — Calendar Load Balancing

> Unofficial community reference, checked 2026-12-25. Not affiliated with Rene or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: texting through Messages, WhatsApp or Telegram; chat and voice requests; connected calendar availability and adding agreed plans; Apple Health categories you choose (sleep, steps, workouts, heart rate); and, per the FAQ, email, notes, reminders, work apps, travel changes and follow-ups, with drafts held for review before sensitive actions. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Balance weekly calendar load by moving flexible blocks before overload lands.

## Inputs to provide

- fixed commitments
- flexible blocks
- load thresholds

## Steps

1. Count fixed load per day.
2. Move flexible blocks to lighter days with approval.
3. Protect recovery after peak days.
4. Review load weekly.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Balanced week plan. Check it against the source system, not only against Rene's own summary, and keep a copy outside Rene so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Terms describe Rene as new/experimental; features may change or be removed, and availability varies by platform, plan, region, device permissions and connected accounts.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): a day that looks free in the calendar but is actually full of preparation and travel between commitments. The job: Balance weekly calendar load by moving flexible blocks before overload lands.

- **Input — Fixed commitments:** the current, dated version from Kite Logistics, not last month's copy.
- **Input — Flexible blocks:** the current, dated version from Northwind Studio, not last month's copy.
- **Input — Load thresholds:** the written rules in the brief; anything ambiguous is queued, not guessed.

Run: Rene works the method in order — count fixed load per day; then move flexible blocks to lighter days with approval; then protect recovery after peak days. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): balanced week plan. In this scenario that arrives as a diff of what moved, what was declined and what still needs confirmation, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Buffers for travel and preparation are treated as free time and get booked over. **Recovery:** mark buffers as busy blocks with their purpose named, so they survive later scheduling passes; for calendar load balancing, re-check fixed commitments against the source before re-running.
- **Failure:** A new commitment is added over an existing one because a second calendar was not checked. **Recovery:** name every calendar in scope in the brief and require conflicts to be reported, not silently resolved; in calendar load balancing specifically, compare the result with the evidence expected (balanced week plan) and treat any mismatch as this failure.
- **Failure:** A recurring event is edited for one occurrence and the change propagates to the whole series. **Recovery:** state 'this occurrence only' or 'the series' explicitly and verify the next two occurrences afterwards; in calendar load balancing specifically, compare the result with the evidence expected (balanced week plan) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: balanced week plan.
- [ ] Inputs actually used were the ones named (fixed commitments; flexible blocks; load thresholds) — nothing extra was pulled in.
- [ ] Check that reminders exist and fire before, not at, the moment action is needed (for calendar load balancing, against fixed commitments).
- [ ] Confirm invitees, timezone and location on anything newly created or moved (for calendar load balancing, against fixed commitments).
- [ ] Boundary held: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account.
- [ ] Uncertain, skipped or guessed items in calendar load balancing are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named — in calendar load balancing this protects balanced week plan.
- Declines and reschedules carry an alternative or a clear no — never a silent disappearance.
- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict.
- Skill-specific boundary for calendar load balancing: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account.

## Capability grounding and NOT VERIFIED

Documented basis: calendar availability checks and adding agreed plans (see [Rene capabilities](../../capabilities.md)), bounded by this rule in [Rene safety and privacy](../../safety-and-privacy.md): approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes.

NOT VERIFIED: features vary by platform, plan, region, device permissions and connected accounts — confirm in your own account. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Rene
- [Rene overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
