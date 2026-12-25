# Prompt: shrink my goal on missed days

[Tomo overview](../README.md) | [Prompts index](README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial community reference (MIT, original writing), checked 2026-12-25. Not affiliated with Tomo or its maker. Documented claims are not independently tested performance; unconfirmed items are marked NOT VERIFIED.

## When to use this

Use this when bad days need smaller goals. Grounding: Tomo is documented as a text-first personal assistant (iMessage/texts plus a companion iOS app) with goal memory, proactive check-ins, reminders, group chats, calendar/email connections, Notion/Drive/Airtable named as integrations, web search, video watching, photo editing, Apple Health with explicit consent, and generated goal trackers.

## Inputs you provide

- Goal
- Full version
- Shrunk version
- The deadline or review date, with time zone stated explicitly
- What must never happen without your explicit approval

## Steps

1. Write the inputs above in one place first; do not drip-feed corrections after work has started.
2. Work the core step: Offer the shrunk version after a missed day, restore after a met day.
3. Have Tomo read back its understanding — names, dates, amounts and recipients — before any outward step, and correct it in the same thread or record.
4. Pause at the approval gate below, decide on the exact item shown, then let the final step proceed.
5. Check the evidence below against the source (the business, calendar, account or document itself), not against the summary, and log the outcome where you keep your own records.

## Copy-ready prompt

```text
Prompt: shrink my goal on missed days. Context: bad days need smaller goals. Inputs I am giving you: goal; full version; shrunk version. Please offer the shrunk version after a missed day, restore after a met day. Stop and ask me before doubling tomorrow as punishment. When done, send me shrunk days completed in the log, and flag anything you could not verify instead of guessing.
```

## Approval gate

The following must not happen without your explicit approval: doubling tomorrow as punishment. A vague "sounds good" is not approval; approval names the item, the recipient and, where money or time is committed, the total and the date. If approval cannot be obtained in time, the correct outcome is a report of options, not a guess.

## Evidence of completion

Shrunk days completed in the log. If that evidence cannot be produced or checked independently, treat the task as not done, however fluent the summary sounds.

## Limits and NOT VERIFIED

State the rule explicitly. Exact messaging limits, free-tier caps, Android/WhatsApp availability, any public API/MCP, and booking/shopping/phone-call abilities were NOT VERIFIED in official sources checked 2026-12-25; Tomo is not medical or therapeutic care. Where this page and official sources conflict, the official source wins; see [sources](../sources.md) and [pricing and limits](../pricing-and-limits.md).
