---
name: rene-deadline-milestone-design
description: "Design preparation milestones backwards from deadlines so work starts early enough. Use with Rene when this exact situation recurs."
---

# Rene — Deadline Milestone Design

> Unofficial community reference, checked 2026-12-25. Not affiliated with Rene or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: texting through Messages, WhatsApp or Telegram; chat and voice requests; connected calendar availability and adding agreed plans; Apple Health categories you choose (sleep, steps, workouts, heart rate); and, per the FAQ, email, notes, reminders, work apps, travel changes and follow-ups, with drafts held for review before sensitive actions. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Design preparation milestones backwards from deadlines so work starts early enough.

## Inputs to provide

- deadline
- work estimate
- milestone offsets
- check-in wording

## Steps

1. Estimate work honestly with buffer.
2. Place milestones backwards.
3. Attach next concrete step per milestone.
4. Replan on missed milestones immediately.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Milestone plan. Check it against the source system, not only against Rene's own summary, and keep a copy outside Rene so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Homepage health positioning versus broader FAQ positioning may indicate a pivot; the full current feature set is NOT VERIFIED.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): a day that looks free in the calendar but is actually full of preparation and travel between commitments. The job: Design preparation milestones backwards from deadlines so work starts early enough.

- **Input — Deadline:** Friday 17:00 Europe/London, hard cutoff.
- **Input — Work estimate:** an estimate of $38, approved up to a $45 cap.
- **Input — Milestone offsets:** short bullet list, plain language, no jargon, decisions first.
- **Input — Check-in wording:** short bullet list, plain language, no jargon, decisions first (for check-in wording specifically, re-checked at run time).

Run: Rene works the method in order — estimate work honestly with buffer; then place milestones backwards; then attach next concrete step per milestone. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): milestone plan. In this scenario that arrives as a diff of what moved, what was declined and what still needs confirmation, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Replan on missed milestones immediately" goes wrong in that the scheduling step creates a plan that fits the calendar but not reality — travel, preparation or another person's constraint was never in the data. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of deadline milestone design.
- **Failure:** A deadline is tracked as a date with no time or timezone, so the reminder fires after the real cutoff. **Recovery:** record deadlines with time and timezone, and set the reminder backwards from the cutoff, not forwards from today; here that means pausing deadline milestone design and confirming deadline with the owner before continuing.
- **Failure:** Buffers for travel and preparation are treated as free time and get booked over. **Recovery:** mark buffers as busy blocks with their purpose named, so they survive later scheduling passes; for deadline milestone design, re-check deadline against the source before re-running.

## Verification checklist

- [ ] Evidence exists and matches the brief: milestone plan.
- [ ] Inputs actually used were the ones named (deadline; work estimate; milestone offsets) — nothing extra was pulled in.
- [ ] Confirm invitees, timezone and location on anything newly created or moved (for deadline milestone design, against deadline).
- [ ] Open the calendar yourself and check the final shape of the day/week against the agreed plan (for deadline milestone design, against deadline).
- [ ] Boundary held: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account.
- [ ] Uncertain, skipped or guessed items in deadline milestone design are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named — in deadline milestone design this protects milestone plan.
- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict.
- Declines and reschedules carry an alternative or a clear no — never a silent disappearance.
- Skill-specific boundary for deadline milestone design: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account.

## Capability grounding and NOT VERIFIED

Grounding: [Rene capabilities](../../capabilities.md) documents chat and voice requests, summaries/artifacts, and task scheduling/management by text (Messages, WhatsApp or Telegram); [Rene safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: outputs can be incomplete or inaccurate and are not a substitute for medical, legal, financial, safety or emergency advice. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Rene
- [Rene overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
