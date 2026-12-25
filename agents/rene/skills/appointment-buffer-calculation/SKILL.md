---
name: rene-appointment-buffer-calculation
description: "Calculate preparation, travel, and recovery buffers per appointment type from your real history. Use with Rene when this exact situation recurs."
---

# Rene — Appointment Buffer Calculation

> Unofficial community reference, checked 2026-12-25. Not affiliated with Rene or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: texting through Messages, WhatsApp or Telegram; chat and voice requests; connected calendar availability and adding agreed plans; Apple Health categories you choose (sleep, steps, workouts, heart rate); and, per the FAQ, email, notes, reminders, work apps, travel changes and follow-ups, with drafts held for review before sensitive actions. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Calculate preparation, travel, and recovery buffers per appointment type from your real history.

## Inputs to provide

- appointment types
- travel times
- preparation needs
- history

## Steps

1. Record actual preparation and travel times per type.
2. Set buffers from worst realistic case, not best.
3. Chain reminders backwards from departure.
4. Adjust after late arrivals.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Buffer table with reminder chains. Check it against the source system, not only against Rene's own summary, and keep a copy outside Rene so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Paid pricing, free limits, credits and entitlements are not clearly published on the official website (checked 2026-12-25); exact paid prices are NOT VERIFIED.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): a day that looks free in the calendar but is actually full of preparation and travel between commitments. The job: Calculate preparation, travel, and recovery buffers per appointment type from your real history.

- **Input — Appointment types:** as written in the brief, with anything missing flagged rather than assumed.
- **Input — Travel times:** out Friday 09:40, back Sunday 21:15, one checked bag.
- **Input — Preparation needs:** the current, dated version from Helios Labs, not last month's copy.
- **Input — History:** the last four weeks of records, treated as background, not proof.

Run: Rene works the method in order — record actual preparation and travel times per type; then set buffers from worst realistic case, not best; then chain reminders backwards from departure. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): buffer table with reminder chains. In this scenario that arrives as a diff of what moved, what was declined and what still needs confirmation, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Chain reminders backwards from departure" goes wrong in that the message/reminder step fires at the wrong time, to the wrong audience, or after the situation has already changed. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of appointment buffer calculation.
- **Failure:** Buffers for travel and preparation are treated as free time and get booked over. **Recovery:** mark buffers as busy blocks with their purpose named, so they survive later scheduling passes; here that means pausing appointment buffer calculation and confirming appointment types with the owner before continuing.
- **Failure:** A recurring event is edited for one occurrence and the change propagates to the whole series. **Recovery:** state 'this occurrence only' or 'the series' explicitly and verify the next two occurrences afterwards; here that means pausing appointment buffer calculation and confirming appointment types with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: buffer table with reminder chains.
- [ ] Inputs actually used were the ones named (appointment types; travel times; preparation needs) — nothing extra was pulled in.
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for appointment buffer calculation, against appointment types).
- [ ] Confirm invitees, timezone and location on anything newly created or moved (for appointment buffer calculation, against appointment types).
- [ ] Boundary held: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account.
- [ ] Uncertain, skipped or guessed items in appointment buffer calculation are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Declines and reschedules carry an alternative or a clear no — never a silent disappearance — in appointment buffer calculation this protects buffer table with reminder chains.
- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named.
- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict.
- Skill-specific boundary for appointment buffer calculation: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account.

## Capability grounding and NOT VERIFIED

This skill relies on Apple Health categories you choose to share (sleep, steps, workouts, heart rate), as documented in [Rene capabilities](../../capabilities.md). The governing rule from [Rene safety and privacy](../../safety-and-privacy.md) is: approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes.

NOT VERIFIED: paid pricing, free limits, credits and entitlements are not clearly published on the official website. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Rene
- [Rene overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
