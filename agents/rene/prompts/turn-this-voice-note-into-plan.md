# Rene — Turn This Voice Note into Plan

> Unofficial community reference, checked 2026-12-25. Not affiliated with Rene or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: texting through Messages, WhatsApp or Telegram; chat and voice requests; connected calendar availability and adding agreed plans; Apple Health categories you choose (sleep, steps, workouts, heart rate); and, per the FAQ, email, notes, reminders, work apps, travel changes and follow-ups, with drafts held for review before sensitive actions. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Turn a voice note dump into a structured plan with dates and owners.

## Inputs to provide

- voice note
- date conventions
- owners

## Copy-ready prompt

```text
Help me with: turn this voice note into plan. Turn a voice note dump into a structured plan with dates and owners
Inputs: voice note, date conventions, owners.
Work in this order: (1) transcribe key points with readback of names and dates. (2) extract actions with owners. (3) flag unclear parts instead of guessing. (4) propose reminders for confirmation.
Stop and ask me before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account.
Report back with: structured plan. Mark anything you could not confirm NOT VERIFIED instead of guessing.
```

## Steps

1. Transcribe key points with readback of names and dates.
2. Extract actions with owners.
3. Flag unclear parts instead of guessing.
4. Propose reminders for confirmation.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Structured plan. Check it against the source system, not only against Rene's own summary, and keep a copy outside Rene so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Homepage health positioning versus broader FAQ positioning may indicate a pivot; the full current feature set is NOT VERIFIED.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Related

- [Prompts index](README.md) — all prompts items for Rene
- [Rene overview](../README.md)
- [Capabilities](../capabilities.md) · [Pricing and limits](../pricing-and-limits.md) · [Safety and privacy](../safety-and-privacy.md) · [Sources](../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
