---
name: rene-reschedule-option-generation
description: "Generate reschedule options from real calendar gaps with trade-offs stated. Use with Rene when this exact situation recurs."
---

# Rene — Reschedule Option Generation

> Unofficial community reference, checked 2026-12-25. Not affiliated with Rene or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: texting through Messages, WhatsApp or Telegram; chat and voice requests; connected calendar availability and adding agreed plans; Apple Health categories you choose (sleep, steps, workouts, heart rate); and, per the FAQ, email, notes, reminders, work apps, travel changes and follow-ups, with drafts held for review before sensitive actions. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Generate reschedule options from real calendar gaps with trade-offs stated.

## Inputs to provide

- meeting to move
- attendees
- gap rules
- buffers

## Steps

1. Find real gaps respecting buffers.
2. Rank options by disruption.
3. Draft message offering options for approval.
4. Confirm new time in writing.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Reschedule options and draft. Check it against the source system, not only against Rene's own summary, and keep a copy outside Rene so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Paid pricing, free limits, credits and entitlements are not clearly published on the official website (checked 2026-12-25); exact paid prices are NOT VERIFIED.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): a day that looks free in the calendar but is actually full of preparation and travel between commitments. The job: Generate reschedule options from real calendar gaps with trade-offs stated.

- **Input — Meeting to move:** the narrow version covering Priya Nair's items only, widened later if it works.
- **Input — Attendees:** Jonas Weber at Northwind Studio, reached through the address/number already on file.
- **Input — Gap rules:** the written rules in the brief; anything ambiguous is queued, not guessed.
- **Input — Buffers:** no interruptions 09:00–11:00; 30-minute buffers around external meetings.

Run: Rene works the method in order — find real gaps respecting buffers; then rank options by disruption; then draft message offering options for approval. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): reschedule options and draft. In this scenario that arrives as a diff of what moved, what was declined and what still needs confirmation, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Rank options by disruption" goes wrong in that the ranking step buries the one item that mattered because its signal was phrased differently from the rest. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of reschedule option generation.
- **Failure:** A new commitment is added over an existing one because a second calendar was not checked. **Recovery:** name every calendar in scope in the brief and require conflicts to be reported, not silently resolved; here that means pausing reschedule option generation and confirming meeting to move with the owner before continuing.
- **Failure:** A deadline is tracked as a date with no time or timezone, so the reminder fires after the real cutoff. **Recovery:** record deadlines with time and timezone, and set the reminder backwards from the cutoff, not forwards from today; here that means pausing reschedule option generation and confirming meeting to move with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: reschedule options and draft.
- [ ] Inputs actually used were the ones named (meeting to move; attendees; gap rules) — nothing extra was pulled in.
- [ ] Confirm invitees, timezone and location on anything newly created or moved (for reschedule option generation, against meeting to move).
- [ ] Check that reminders exist and fire before, not at, the moment action is needed (for reschedule option generation, against meeting to move).
- [ ] Boundary held: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account.
- [ ] Uncertain, skipped or guessed items in reschedule option generation are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Declines and reschedules carry an alternative or a clear no — never a silent disappearance — in reschedule option generation this protects reschedule options and draft.
- Private calendar details (health, family, job search) are not shared with attendees or other accounts to explain a conflict.
- Adding, moving or cancelling anything other people rely on waits for your explicit yes, with who is affected named.
- Skill-specific boundary for reschedule option generation: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account.

## Capability grounding and NOT VERIFIED

This skill relies on calendar availability checks and adding agreed plans, as documented in [Rene capabilities](../../capabilities.md). The governing rule from [Rene safety and privacy](../../safety-and-privacy.md) is: approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes.

NOT VERIFIED: features vary by platform, plan, region, device permissions and connected accounts — confirm in your own account. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Rene
- [Rene overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
