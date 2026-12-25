---
name: szn-splitting-multi-recipient-tasks
description: Split multi-recipient tasks into safe parts with szn. Use when one ask touches several recipients with different consent. Approval-gated, evidence-checked, unofficial reference.
---

# Split multi-recipient tasks into safe parts

[szn overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference (MIT, original writing), checked 2026-12-25. Not affiliated with szn or its maker. Documented claims are not independently tested performance; unconfirmed items are marked NOT VERIFIED.

## When to use this

Use this when one ask touches several recipients with different consent. Grounding: szn is documented as an early-preview, invitation-gated, messaging-first representative (initially iMessage) with its own name, email address and phone number, meant to contact third parties by phone, email and text and to help with scheduling, bookings, purchases, follow-ups and monitoring.

## Inputs you provide

- Recipient list
- Per-recipient message
- Order of contact
- Dependencies
- The deadline or review date, with time zone stated explicitly
- What must never happen without your explicit approval

## Steps

1. Write the inputs above in one place first; do not drip-feed corrections after work has started.
2. Work the core step: Split into per-recipient sub-tasks, sequence dependencies, and approve each outward message.
3. Have szn read back its understanding — names, dates, amounts and recipients — before any outward step, and correct it in the same thread or record.
4. Pause at the approval gate below, decide on the exact item shown, then let the final step proceed.
5. Check the evidence below against the source (the business, calendar, account or document itself), not against the summary, and log the outcome where you keep your own records.

## Approval gate

The following must not happen without your explicit approval: one blanket approval covering all recipients. A vague "sounds good" is not approval; approval names the item, the recipient and, where money or time is committed, the total and the date. If approval cannot be obtained in time, the correct outcome is a report of options, not a guess.

## Evidence of completion

Per-recipient records with individual approvals. If that evidence cannot be produced or checked independently, treat the task as not done, however fluent the summary sounds.

## Worked example

Illustrative, not a transcript. Situation: you want a school office contacted once, during business hours, about rescheduling to Thursday 21 January 2027. The skill's job here: Use this when one ask touches several recipients with different consent.

- **Input you send szn:** "Split multi-recipient tasks into safe parts. I am giving you: Recipient list; Per-recipient message; Order of contact; Dependencies. Constraints: deadline Thursday 21 January 2027, and stop for my approval of the exact wording and recipient before contacting anyone. Report back with evidence I can check, not just a summary."
- **What happens:** You state the goal, constraints and approval point in the thread; szn reads back names, dates and amounts before any outward step, and pauses at the approval gate for your explicit yes. The hard gate here: one blanket approval covering all recipients must not happen without your explicit approval.
- **Output you should get back:** Per-recipient records with individual approvals. In this example that means a call summary naming who answered, what was promised and by when, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** a summary saying "they agreed" with no sent copy, no named person and no date.

## Failure modes and recovery

- **Tone escalation:** persistence reads as pressure and a school office disengages or opts out. Recovery: cap attempts in advance, space them, and stop at the first refusal or STOP.
- **Voicemail overshare:** detailed personal information is left on a shared voicemail. Recovery: pre-approve a minimal voicemail script: name, topic, callback number, nothing else.
- **Promise without a name:** "they said yes" but nobody identifiable promised anything. Recovery: require the name of who agreed and written confirmation for anything that commits money or time.
- **Gate bypass:** one blanket approval covering all recipients happens before you approve, because the thread sounded agreeable. Recovery: restate the gate as a standing rule ("a vague sounds-good is not approval"), undo what can be undone immediately, and require approval naming the item, recipient and total/date next time.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: per-recipient records with individual approvals.
- [ ] Any commitment has a named person, a date and a written confirmation.
- [ ] Attempt count stayed within the cap you set, and opt-outs were honoured immediately.
- [ ] The read-back matches your inputs exactly: Recipient list; Per-recipient message; Order of contact.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Consent is per channel: permission to email is not permission to call or text.
- Never send secrets, codes or full account details to a third party through the agent.
- szn acts as your representative with its own name, email and phone number; recipients must never be misled about who is contacting them.

## Capability grounding

This skill relies on contacting businesses and third parties by phone, email and text on your behalf (documented in the official privacy policy); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: country eligibility, usage caps and pricing are NOT VERIFIED in sources checked 2026-12-25. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Limits and NOT VERIFIED

A refusal from one recipient must not leak into messages to others. Pricing, country eligibility, usage caps and spending/approval rules were NOT VERIFIED in sources checked 2026-12-25, and the iMessage connection method is not publicly documented; treat any capability not visible in your account as unavailable, not as a soft yes. Where this page and official sources conflict, the official source wins; see [sources](../../sources.md) and [pricing and limits](../../pricing-and-limits.md).
