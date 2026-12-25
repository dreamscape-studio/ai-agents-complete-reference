---
name: rene-travel-timeline-construction
description: "Construct travel timelines from confirmations with buffers and cascade rules. Use with Rene when this exact situation recurs."
---

# Rene — Travel Timeline Construction

> Unofficial community reference, checked 2026-12-25. Not affiliated with Rene or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: texting through Messages, WhatsApp or Telegram; chat and voice requests; connected calendar availability and adding agreed plans; Apple Health categories you choose (sleep, steps, workouts, heart rate); and, per the FAQ, email, notes, reminders, work apps, travel changes and follow-ups, with drafts held for review before sensitive actions. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Construct travel timelines from confirmations with buffers and cascade rules.

## Inputs to provide

- confirmations
- buffer rules
- cascade rules
- breakthrough wording

## Steps

1. Extract times with timezones named.
2. Add preparation and transfer buffers.
3. Define change cascades.
4. Verify against originals.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Verified travel timeline. Check it against the source system, not only against Rene's own summary, and keep a copy outside Rene so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Homepage health positioning versus broader FAQ positioning may indicate a pivot; the full current feature set is NOT VERIFIED.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): a family visit booked around a fixed event, with one traveller arriving a day after the others. The job: Construct travel timelines from confirmations with buffers and cascade rules.

- **Input — Confirmations:** confirmation number plus a screenshot/link that can be checked in under a minute.
- **Input — Buffer rules:** the written rules in the brief; anything ambiguous is queued, not guessed.
- **Input — Cascade rules:** the written rules in the brief; anything ambiguous is queued, not guessed (for cascade rules specifically, re-checked at run time).
- **Input — Breakthrough wording:** short bullet list, plain language, no jargon, decisions first.

Run: Rene works the method in order — extract times with timezones named; then add preparation and transfer buffers; then define change cascades. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): verified travel timeline. In this scenario that arrives as a one-page trip sheet: legs, confirmations, and what changed since booking, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Extract times with timezones named" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of travel timeline construction.
- **Failure:** A change to one leg silently invalidates the hotel, ride or meeting anchored to the old time. **Recovery:** list everything anchored to the changed time and re-confirm each anchor explicitly; here that means pausing travel timeline construction and confirming confirmations with the owner before continuing.
- **Failure:** Times are handled in the wrong timezone, so a reminder or pickup fires hours early or late. **Recovery:** restate every time with its timezone named, and convert the two most critical ones by hand to check; for travel timeline construction, re-check confirmations against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: verified travel timeline.
- [ ] Inputs actually used were the ones named (confirmations; buffer rules; cascade rules) — nothing extra was pulled in.
- [ ] Open each confirmation yourself and match date, time, timezone and name spelling against the plan (for travel timeline construction, against confirmations).
- [ ] Confirm cancellation/change terms for anything prepaid, in writing, before the trip starts (for travel timeline construction, against confirmations).
- [ ] Boundary held: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account.
- [ ] Uncertain, skipped or guessed items in travel timeline construction are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Keep your own copies of confirmations outside the agent so a service outage on travel day cannot strand you — in travel timeline construction this protects verified travel timeline.
- Bookings, cancellations and changes that cost money wait for explicit approval with the fare rules shown.
- Passport, ID and payment details never go into chat; share only the minimum a booking step actually needs, through the provider's own flow.
- Skill-specific boundary for travel timeline construction: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account.

## Capability grounding and NOT VERIFIED

Grounding: [Rene capabilities](../../capabilities.md) documents calendar availability checks and adding agreed plans; [Rene safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: outputs can be incomplete or inaccurate and are not a substitute for medical, legal, financial, safety or emergency advice. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Rene
- [Rene overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
