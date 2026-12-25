# Rene — What Changed Since Yesterday

> Unofficial community reference, checked 2026-12-25. Not affiliated with Rene or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: texting through Messages, WhatsApp or Telegram; chat and voice requests; connected calendar availability and adding agreed plans; Apple Health categories you choose (sleep, steps, workouts, heart rate); and, per the FAQ, email, notes, reminders, work apps, travel changes and follow-ups, with drafts held for review before sensitive actions. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Report only material changes since yesterday across calendar, mail, and travel.

## Inputs to provide

- change definition
- sources
- length cap

## Copy-ready prompt

```text
Help me with: what changed since yesterday. Report only material changes since yesterday across calendar, mail, and travel
Inputs: change definition, sources, length cap.
Work in this order: (1) compare current state with yesterday. (2) quote changed fields old versus new. (3) ignore cosmetic changes. (4) say explicitly if nothing material changed.
Stop and ask me before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account.
Report back with: change report. Mark anything you could not confirm NOT VERIFIED instead of guessing.
```

## Steps

1. Compare current state with yesterday.
2. Quote changed fields old versus new.
3. Ignore cosmetic changes.
4. Say explicitly if nothing material changed.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Change report. Check it against the source system, not only against Rene's own summary, and keep a copy outside Rene so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Cross-channel continuity of memory and standing rules between Messages, WhatsApp and Telegram is NOT VERIFIED.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Related

- [Prompts index](README.md) — all prompts items for Rene
- [Rene overview](../README.md)
- [Capabilities](../capabilities.md) · [Pricing and limits](../pricing-and-limits.md) · [Safety and privacy](../safety-and-privacy.md) · [Sources](../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
