# Rene — Weekly Load Warning Prompt

> Unofficial community reference, checked 2026-12-25. Not affiliated with Rene or its maker; official sources win on conflict. Original writing under the repository MIT licence. Documented boundary: texting through Messages, WhatsApp or Telegram; chat and voice requests; connected calendar availability and adding agreed plans; Apple Health categories you choose (sleep, steps, workouts, heart rate); and, per the FAQ, email, notes, reminders, work apps, travel changes and follow-ups, with drafts held for review before sensitive actions. Anything unconfirmed is marked NOT VERIFIED.

## When to use it

Warn me where next week's calendar load threatens recovery.

## Inputs to provide

- next week calendar
- density thresholds
- recovery rules

## Copy-ready prompt

```text
Help me with: weekly load warning prompt. Warn me where next week's calendar load threatens recovery
Inputs: next week calendar, density thresholds, recovery rules.
Work in this order: (1) count meeting density and back-to-back runs. (2) quote the riskiest days. (3) suggest specific declines or buffers. (4) draft messages for approval.
Stop and ask me before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account.
Report back with: load warning report. Mark anything you could not confirm NOT VERIFIED instead of guessing.
```

## Steps

1. Count meeting density and back-to-back runs.
2. Quote the riskiest days.
3. Suggest specific declines or buffers.
4. Draft messages for approval.

## Approval gate

Stop and get an explicit yes from the user before sending a message in your name, adding or moving a calendar commitment, sharing a new Apple Health category, or changing a booking or account. A vague acknowledgement, an emoji, or silence in a busy thread is not approval for this item; the approval must name what is being approved and any ceiling that applies.

## Evidence of done

Load warning report. Check it against the source system, not only against Rene's own summary, and keep a copy outside Rene so an account or service change cannot erase the record.

## Limits and NOT VERIFIED

- Terms describe Rene as new/experimental; features may change or be removed, and availability varies by platform, plan, region, device permissions and connected accounts.
- This page is a method, not a guarantee: vendor-documented capabilities are claims, and reliability for this exact use is NOT VERIFIED until you have run it on low-stakes cases and inspected the evidence.
- If any step requires a capability, integration, channel, or plan entitlement that is not visible in your own account, treat it as NOT VERIFIED and use the manual fallback in the steps instead of assuming it exists.

## Related

- [Prompts index](README.md) — all prompts items for Rene
- [Rene overview](../README.md)
- [Capabilities](../capabilities.md) · [Pricing and limits](../pricing-and-limits.md) · [Safety and privacy](../safety-and-privacy.md) · [Sources](../sources.md)

---

Original writing for AI Agents - Complete - Reference, MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
