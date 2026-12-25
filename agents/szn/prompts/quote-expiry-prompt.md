# Prompt: warn me before my best quote expires

[szn overview](../README.md) | [Prompts index](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference (MIT, original writing), checked 2026-12-25. Not affiliated with szn or its maker. Documented claims are not independently tested performance; unconfirmed items are marked NOT VERIFIED.

## When to use this

Use this when gathered quotes lapse on different dates. Grounding: szn is documented as an early-preview, invitation-gated, messaging-first representative (initially iMessage) with its own name, email address and phone number, meant to contact third parties by phone, email and text and to help with scheduling, bookings, purchases, follow-ups and monitoring.

## Inputs you provide

- Quote table
- Expiry dates
- Decision deadline
- The deadline or review date, with time zone stated explicitly
- What must never happen without your explicit approval

## Steps

1. Write the inputs above in one place first; do not drip-feed corrections after work has started.
2. Work the core step: Warn me before the best quote lapses and re-quote only if I approve.
3. Have szn read back its understanding — names, dates, amounts and recipients — before any outward step, and correct it in the same thread or record.
4. Pause at the approval gate below, decide on the exact item shown, then let the final step proceed.
5. Check the evidence below against the source (the business, calendar, account or document itself), not against the summary, and log the outcome where you keep your own records.

## Copy-ready prompt

```text
Prompt: warn me before my best quote expires. Context: gathered quotes lapse on different dates. Inputs I am giving you: quote table; expiry dates; decision deadline. Please warn me before the best quote lapses and re-quote only if I approve. Stop and ask me before accepting a quote to beat expiry. When done, send me a warning naming quote, expiry and price gap, and flag anything you could not verify instead of guessing.
```

## Approval gate

The following must not happen without your explicit approval: accepting a quote to beat expiry. A vague "sounds good" is not approval; approval names the item, the recipient and, where money or time is committed, the total and the date. If approval cannot be obtained in time, the correct outcome is a report of options, not a guess.

## Evidence of completion

A warning naming quote, expiry and price gap. If that evidence cannot be produced or checked independently, treat the task as not done, however fluent the summary sounds.

## Limits and NOT VERIFIED

Expiry pressure is a sales tactic. Pricing, country eligibility, usage caps and spending/approval rules were NOT VERIFIED in sources checked 2026-12-25, and the iMessage connection method is not publicly documented; treat any capability not visible in your account as unavailable, not as a soft yes. Where this page and official sources conflict, the official source wins; see [sources](../sources.md) and [pricing and limits](../pricing-and-limits.md).
