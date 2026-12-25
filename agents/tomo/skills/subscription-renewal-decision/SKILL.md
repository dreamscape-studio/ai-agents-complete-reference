---
name: tomo-subscription-renewal-decision
description: Decide Tomo renewal on evidence with Tomo. Use when auto-renewal punishes inattention. Approval-gated, evidence-checked, unofficial reference.
---

# Decide Tomo renewal on evidence

[Tomo overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference (MIT, original writing), checked 2026-12-25. Not affiliated with Tomo or its maker. Documented claims are not independently tested performance; unconfirmed items are marked NOT VERIFIED.

## When to use this

Use this when auto-renewal punishes inattention. Grounding: Tomo is documented as a text-first personal assistant (iMessage/texts plus a companion iOS app) with goal memory, proactive check-ins, reminders, group chats, calendar/email connections, Notion/Drive/Airtable named as integrations, web search, video watching, photo editing, Apple Health with explicit consent, and generated goal trackers.

## Inputs you provide

- Price
- Renewal date
- Usage evidence
- Outcomes
- The deadline or review date, with time zone stated explicitly
- What must never happen without your explicit approval

## Steps

1. Write the inputs above in one place first; do not drip-feed corrections after work has started.
2. Work the core step: Review usage and outcomes before renewal and decide explicitly.
3. Have Tomo read back its understanding — names, dates, amounts and recipients — before any outward step, and correct it in the same thread or record.
4. Pause at the approval gate below, decide on the exact item shown, then let the final step proceed.
5. Check the evidence below against the source (the business, calendar, account or document itself), not against the summary, and log the outcome where you keep your own records.

## Approval gate

The following must not happen without your explicit approval: renewing by inertia. A vague "sounds good" is not approval; approval names the item, the recipient and, where money or time is committed, the total and the date. If approval cannot be obtained in time, the correct outcome is a report of options, not a guess.

## Evidence of completion

A dated keep or cancel decision. If that evidence cannot be produced or checked independently, treat the task as not done, however fluent the summary sounds.

## Worked example

Illustrative, not a transcript. Situation: a subscription list renews or falls due on Wednesday 27 January 2027 and the decision is keep, shrink or cancel. The skill's job here: Use this when auto-renewal punishes inattention.

- **Input you send Tomo:** "Decide Tomo renewal on evidence. I am giving you: Price; Renewal date; Usage evidence; Outcomes. Constraints: start/review date Wednesday 27 January 2027, and use only the dates and amounts I volunteer, label estimates as estimates, and never make payments for me. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back. The hard gate here: renewing by inertia must not happen without your explicit approval.
- **Output you should get back:** A dated keep or cancel decision. In this example that means a tally/trend note separating your reported numbers from estimates, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** a confident balance or payoff date computed from numbers you never provided.

## Failure modes and recovery

- **Invented figures:** the agent fills gaps in your numbers with plausible estimates presented as fact. Recovery: only amounts/dates you volunteer are used; estimates are labelled estimates.
- **Reminder after the fact:** the check-in lands after the due date it was meant to protect. Recovery: reminders are set before due dates with enough lead time to act.
- **Screenshot overshare:** a bank screenshot exposes account numbers or unrelated balances. Recovery: crop/redact before sending; never share credentials or full account numbers.
- **Gate bypass:** renewing by inertia happens before you approve, because the thread sounded agreeable. Recovery: restate the gate as a standing rule ("a vague sounds-good is not approval"), undo what can be undone immediately, and require approval naming the item, recipient and total/date next time.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: a dated keep or cancel decision.
- [ ] Reminders fire before due dates, tested once.
- [ ] The trend states its coverage and labels estimates as estimates.
- [ ] The read-back matches your inputs exactly: Price; Renewal date; Usage evidence.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Never share account numbers, bank credentials or one-time codes for budgeting or payoff tracking.
- Money details stay out of group chats unless you explicitly choose to share them.
- A group chat is not private: Tomo receives everything in it and replies are visible to all participants.

## Capability grounding

This skill relies on text-first chat with goal memory and proactive check-ins about habits and progress (documented); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: public API/MCP/SDK, exact model identity, message caps, Android app and WhatsApp channel are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Limits and NOT VERIFIED

Purchases are non-refundable unless expressly stated. Exact messaging limits, free-tier caps, Android/WhatsApp availability, any public API/MCP, and booking/shopping/phone-call abilities were NOT VERIFIED in official sources checked 2026-12-25; Tomo is not medical or therapeutic care. Where this page and official sources conflict, the official source wins; see [sources](../../sources.md) and [pricing and limits](../../pricing-and-limits.md).
