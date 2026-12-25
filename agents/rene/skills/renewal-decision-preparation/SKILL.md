---
name: rene-renewal-decision-preparation
description: "Prepare renewal decisions before charges: usage, alternatives, and cancellation path. Use with Rene when this exact situation recurs."
---

# Rene — Renewal Decision Preparation

> Unofficial community reference, checked 2026-12-25. Not affiliated with Rene or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: texting through Messages, WhatsApp or Telegram; chat and voice requests; connected calendar availability and adding agreed plans; Apple Health categories you choose (sleep, steps, workouts, heart rate); and, per the FAQ, email, notes, reminders, work apps, travel changes and follow-ups, with drafts held for review before sensitive actions. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Prepare renewal decisions before charges: usage, alternatives, and cancellation path.

## Inputs to provide

- renewal list
- usage notes
- alternatives
- deadlines

## Steps

1. Gather usage evidence per renewal.
2. Note alternatives and switching cost.
3. Locate cancellation path early.
4. Decide before warning deadline.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Renewal decision briefs. Check it against the source system, not only against Rene's own summary, and keep a copy outside Rene so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Cross-channel continuity of memory and standing rules between Messages, WhatsApp and Telegram is NOT VERIFIED.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Worked example

Illustrative scenario (invented details): a month-end pile-up where three supplier invoices, a card charge and a renewal all land in the same week. The job: Prepare renewal decisions before charges: usage, alternatives, and cancellation path.

- **Input — Renewal list:** the current list of 42 items, frozen at the start of the run.
- **Input — Usage notes:** the current, dated version from Marina Dental, not last month's copy.
- **Input — Alternatives:** stop and report with the two closest options instead of improvising.
- **Input — Deadlines:** Friday 17:00 Europe/London, hard cutoff.

Run: Rene works the method in order — gather usage evidence per renewal; then note alternatives and switching cost; then locate cancellation path early. The remaining steps (1 more) run only after that checkpoint.

Output (evidence of done): renewal decision briefs. In this scenario that arrives as an itemised list with amounts, dates and the running total against the ceiling, dated and checkable against the source in under a minute.

Boundary in play: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account. In the scenario that is the moment the run pauses rather than improvising.

## Failure modes and recovery

- **Failure:** Step failure — "Gather usage evidence per renewal" goes wrong in that the extraction step silently misses or misreads a field (a date in an attachment, a negated clause, a second page). **Recovery:** stop at that step, preserve the partial output and the source it came from, fix the brief or selection rule, and re-run only the affected items of renewal decision preparation.
- **Failure:** A total is accepted even though the line items sum to a different amount (tax or a discount applied twice). **Recovery:** stop that item, show both figures side by side, and queue it for a human decision instead of forcing a match; in renewal decision preparation specifically, compare the result with the evidence expected (renewal decision briefs) and treat any mismatch as this failure.
- **Failure:** A price, credit balance or ceiling quoted earlier has changed by the time the action runs. **Recovery:** re-read the current figure at action time and re-approve if it moved beyond the agreed tolerance; in renewal decision preparation specifically, compare the result with the evidence expected (renewal decision briefs) and treat any mismatch as this failure.

## Verification checklist

- [ ] Evidence exists and matches the brief: renewal decision briefs.
- [ ] Inputs actually used were the ones named (renewal list; usage notes; alternatives) — nothing extra was pulled in.
- [ ] Confirm no duplicate exists by searching the ledger/account for the same amount within seven days (for renewal decision preparation, against renewal list).
- [ ] Check the final balance or remaining credit against the ceiling you set, not against the agent's summary (for renewal decision preparation, against renewal list).
- [ ] Boundary held: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account.
- [ ] Uncertain, skipped or guessed items in renewal decision preparation are listed explicitly, not smoothed over in the summary.

## Safety boundaries

- Drafts and proposals are the default output; paying, marking paid or confirming a purchase is a separate, explicitly approved step — in renewal decision preparation this protects renewal decision briefs.
- Money movement stays approval-gated with the exact amount, recipient and account shown; a vague 'go ahead' from earlier in the thread does not cover a new amount.
- One ceiling counts everything — plan price, credits, top-ups and the purchase itself — so small charges cannot leak past the limit unnoticed.
- Skill-specific boundary for renewal decision preparation: stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account.

## Capability grounding and NOT VERIFIED

This skill relies on email, calendar, notes, reminders, work apps, travel changes and follow-ups per the FAQ, as documented in [Rene capabilities](../../capabilities.md). The governing rule from [Rene safety and privacy](../../safety-and-privacy.md) is: money ceilings — plan price and any credits count toward one ceiling you set, with pricing not clearly published.

NOT VERIFIED: terms describe Rene as new/experimental; features may change or be removed, and the full current feature set is NOT VERIFIED. Confirm the relevant entitlement, limit or behaviour in your own Rene account before relying on this skill for anything consequential, and keep the manual fallback from the steps above if it is absent.

## Related

- [Skills index](../../skills/README.md) — all skills items for Rene
- [Rene overview](../../README.md)
- [Capabilities](../../capabilities.md) · [Pricing and limits](../../pricing-and-limits.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
