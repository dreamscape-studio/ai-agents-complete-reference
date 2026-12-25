# Rene — Triage My Captured Notes

> Unofficial community reference, checked 2026-12-25. Not affiliated with Rene or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: texting through Messages, WhatsApp or Telegram; chat and voice requests; connected calendar availability and adding agreed plans; Apple Health categories you choose (sleep, steps, workouts, heart rate); and, per the FAQ, email, notes, reminders, work apps, travel changes and follow-ups, with drafts held for review before sensitive actions. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Triage captured notes into reminders, plans, reference, and delete.

## Inputs to provide

- captured notes
- triage rules
- confirmation needs

## Copy-ready prompt

```text
Help me with: triage my captured notes. Triage captured notes into reminders, plans, reference, and delete
Inputs: captured notes, triage rules, confirmation needs.
Work in this order: (1) classify each note by next action. (2) propose reminders with dates. (3) flag ambiguous notes. (4) create only what I confirm.
Stop and ask me before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account.
Report back with: triaged notes. Mark anything you could not confirm NOT VERIFIED instead of guessing.
```

## Steps

1. Classify each note by next action.
2. Propose reminders with dates.
3. Flag ambiguous notes.
4. Create only what I confirm.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Triaged notes. Check it against the source system, not only against Rene's own summary, and keep a copy outside Rene so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Outputs can be incomplete or inaccurate and are not a substitute for medical, legal, financial, safety or emergency advice. Health-related items here are general scheduling information only.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Related

- [Prompts index](README.md) — all prompts items for Rene
- [Rene overview](../README.md)
- [Capabilities](../capabilities.md) · [Pricing and limits](../pricing-and-limits.md) · [Safety and privacy](../safety-and-privacy.md) · [Sources](../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
