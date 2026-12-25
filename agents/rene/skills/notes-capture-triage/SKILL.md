---
name: rene-notes-capture-triage
description: "Triage captured notes into reminders, plans, reference, or delete. Use with Rene when this exact situation recurs."
---

# Rene — Notes Capture Triage

> Unofficial community reference, checked 2026-12-25. Not affiliated with Rene or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: texting through Messages, WhatsApp or Telegram; chat and voice requests; connected calendar availability and adding agreed plans; Apple Health categories you choose (sleep, steps, workouts, heart rate); and, per the FAQ, email, notes, reminders, work apps, travel changes and follow-ups, with drafts held for review before sensitive actions. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Triage captured notes into reminders, plans, reference, or delete.

## Inputs to provide

- captured notes
- triage rules
- review cadence

## Steps

1. Classify each capture by next action.
2. Convert dated items to reminders with confirmation.
3. File reference notes.
4. Delete noise explicitly.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Triaged capture list. Check it against the source system, not only against Rene's own summary, and keep a copy outside Rene so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Terms describe Rene as new/experimental; features may change or be removed, and availability varies by platform, plan, region, device permissions and connected accounts.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): correcting a wrong 'fact' the agent has been confidently reusing for weeks. The job: Triage captured notes into reminders, plans, reference, or delete.

- **Input — Captured notes:** $300 for the month, with $86 already used.
- **Input — Triage rules:** the written rules in the brief; anything ambiguous is queued, not guessed.
- **Input — Review cadence:** the next 14 days only, then review.

Run: Rene works the method in order — classify each capture by next action; then convert dated items to reminders with confirmation; then file reference notes. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): triaged capture list. In this scenario that arrives as a statement of what is now believed/stored, with the correction replacing the old fact, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Classify each capture by next action" goes wrong in that the ranking step buries the one item that mattered because its signal was phrased differently from the rest. **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of notes capture triage.
- **Failure:** There is no export, so leaving the service means losing everything it learned. **Recovery:** export memory/notes on a schedule and keep the copy somewhere you control; here that means pausing notes capture triage and confirming captured notes with the owner before continuing.
- **Failure:** Sensitive context about other people is stored or resurfaced in the wrong conversation. **Recovery:** keep people-notes factual and minimal, and exclude sensitive topics from memory entirely; here that means pausing notes capture triage and confirming captured notes with the owner before continuing.

## Verification checklist

- [ ] Evidence exists and matches the brief: triaged capture list.
- [ ] Inputs actually used were the ones named (captured notes; triage rules; review cadence) — nothing extra was pulled in.
- [ ] Ask the agent to state what it believes about the topic and compare it with reality (for notes capture triage, against captured notes).
- [ ] Confirm an export exists, is recent, and opens correctly (for notes capture triage, against captured notes).
- [ ] Boundary held: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account.
- [ ] Uncertain, skipped or guessed items in notes capture triage are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Notes about other people stay minimal and factual; they are your working memory, not a dossier to share — in notes capture triage this protects triaged capture list.
- Decide in advance which topics are never stored — health, money, family, credentials — and enforce the exclusion list.
- Corrections replace, not accumulate: an old wrong fact left beside the new one will resurface.
- Skill-specific boundary for notes capture triage: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account.

## Capability grounding and NOT VERIFIED

Grounding: [Rene capabilities](../../capabilities.md) documents email, calendar, notes, reminders, work apps, travel changes and follow-ups per the FAQ; [Rene safety and privacy](../../safety-and-privacy.md) sets this boundary: approval gates — sending in your name, writing to the calendar and changing plans for other people wait for your explicit yes. Vendor documentation is a claim, not independent proof of reliability for this exact use.

NOT VERIFIED: terms describe Rene as new/experimental; features may change or be removed, and the full current feature set is NOT VERIFIED. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Rene
- [Rene overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
