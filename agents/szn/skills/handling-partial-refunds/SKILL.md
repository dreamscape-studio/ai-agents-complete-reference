---
name: szn-handling-partial-refunds
description: Handle partial refunds and credits through szn with szn. Use when a business offers part-refund or credit instead of full refund. Approval-gated, evidence-checked, unofficial reference.
---

# Handle partial refunds and credits through szn

[szn overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference (MIT, original writing), checked 2026-12-25. Not affiliated with szn or its maker. Documented claims are not independently tested performance; unconfirmed items are marked NOT VERIFIED.

## When to use this

Use this when a business offers part-refund or credit instead of full refund. Grounding: szn is documented as an early-preview, invitation-gated, messaging-first representative (initially iMessage) with its own name, email address and phone number, meant to contact third parties by phone, email and text and to help with scheduling, bookings, purchases, follow-ups and monitoring.

## Inputs you provide

- Original payment
- Offer terms
- Credit expiry
- Your minimum acceptable
- The deadline or review date, with time zone stated explicitly
- What must never happen without your explicit approval

## Steps

1. Write the inputs above in one place first; do not drip-feed corrections after work has started.
2. Work the core step: Get the offer in writing, compare against your minimum, and accept only on your approval.
3. Have szn read back its understanding — names, dates, amounts and recipients — before any outward step, and correct it in the same thread or record.
4. Pause at the approval gate below, decide on the exact item shown, then let the final step proceed.
5. Check the evidence below against the source (the business, calendar, account or document itself), not against the summary, and log the outcome where you keep your own records.

## Approval gate

The following must not happen without your explicit approval: accepting credit with a short expiry by default. A vague "sounds good" is not approval; approval names the item, the recipient and, where money or time is committed, the total and the date. If approval cannot be obtained in time, the correct outcome is a report of options, not a guess.

## Evidence of completion

Written offer terms and the eventual statement line. If that evidence cannot be produced or checked independently, treat the task as not done, however fluent the summary sounds.

## Worked example

Illustrative, not a transcript. Situation: a $480 charge from a repair shop lands on Saturday 30 January 2027 and does not match the quote you approved. The skill's job here: Use this when a business offers part-refund or credit instead of full refund.

- **Input you send szn:** "Handle partial refunds and credits through szn. I am giving you: Original payment; Offer terms; Credit expiry; Your minimum acceptable. Constraints: deadline Saturday 30 January 2027, and stop for my explicit approval before anything irreversible, external or over $480. Report back with evidence I can check, not just a summary."
- **What happens:** You state the goal, constraints and approval point in the thread; szn reads back names, dates and amounts before any outward step, and pauses at the approval gate for your explicit yes. The hard gate here: accepting credit with a short expiry by default must not happen without your explicit approval.
- **Output you should get back:** Written offer terms and the eventual statement line. In this example that means a dated statement line or receipt showing the exact total, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** a cheerful "all sorted" with no total, no fee breakdown and no statement line to check against.

## Failure modes and recovery

- **Approval drift:** a small approved amount quietly becomes a larger recurring charge. Recovery: approve a named total and a named end date; treat any increase as a new decision.
- **Credit instead of refund:** you are offered expiring credit when you asked for money back. Recovery: state your minimum acceptable outcome up front and get the offer terms, including expiry, in writing.
- **Double charge:** the same $480 appears twice under slightly different descriptors. Recovery: match descriptor, date and amount against your log before disputing, so the dispute names the duplicate precisely.
- **Gate bypass:** accepting credit with a short expiry by default happens before you approve, because the thread sounded agreeable. Recovery: restate the gate as a standing rule ("a vague sounds-good is not approval"), undo what can be undone immediately, and require approval naming the item, recipient and total/date next time.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: written offer terms and the eventual statement line.
- [ ] Any recurring element has a named renewal date and a cancellation route you have seen.
- [ ] The all-in total (fees included) matches the amount you approved, to the cent.
- [ ] The read-back matches your inputs exactly: Original payment; Offer terms; Credit expiry.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Never share full card numbers, bank credentials or one-time codes to "speed up" a payment or refund.
- A spending ceiling you set is a hard stop, not a target to negotiate upward mid-task.
- szn acts as your representative with its own name, email and phone number; recipients must never be misled about who is contacting them.

## Capability grounding

This skill relies on web browsing, comparing options and purchases (documented in launch reporting); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: pricing, usage caps and spending/approval rules are NOT VERIFIED in sources checked 2026-12-25. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Limits and NOT VERIFIED

Credits expire quietly; diary the expiry the day you accept. Pricing, country eligibility, usage caps and spending/approval rules were NOT VERIFIED in sources checked 2026-12-25, and the iMessage connection method is not publicly documented; treat any capability not visible in your account as unavailable, not as a soft yes. Where this page and official sources conflict, the official source wins; see [sources](../../sources.md) and [pricing and limits](../../pricing-and-limits.md).
