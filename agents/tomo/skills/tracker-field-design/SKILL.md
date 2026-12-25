---
name: tomo-tracker-field-design
description: Design generated tracker fields that stay useful with Tomo. Use when fields chosen in week one must fit month six. Approval-gated, evidence-checked, unofficial reference.
---

# Design generated tracker fields that stay useful

[Tomo overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference (MIT, original writing), checked 2026-12-25. Not affiliated with Tomo or its maker. Documented claims are not independently tested performance; unconfirmed items are marked NOT VERIFIED.

## When to use this

Use this when fields chosen in week one must fit month six. Grounding: Tomo is documented as a text-first personal assistant (iMessage/texts plus a companion iOS app) with goal memory, proactive check-ins, reminders, group chats, calendar/email connections, Notion/Drive/Airtable named as integrations, web search, video watching, photo editing, Apple Health with explicit consent, and generated goal trackers.

## Inputs you provide

- Goal
- Fields
- Update source
- Review cadence
- The deadline or review date, with time zone stated explicitly
- What must never happen without your explicit approval

## Steps

1. Write the inputs above in one place first; do not drip-feed corrections after work has started.
2. Work the core step: Choose few fields, feed them from proof, and prune monthly.
3. Have Tomo read back its understanding — names, dates, amounts and recipients — before any outward step, and correct it in the same thread or record.
4. Pause at the approval gate below, decide on the exact item shown, then let the final step proceed.
5. Check the evidence below against the source (the business, calendar, account or document itself), not against the summary, and log the outcome where you keep your own records.

## Approval gate

The following must not happen without your explicit approval: fields nobody updates. A vague "sounds good" is not approval; approval names the item, the recipient and, where money or time is committed, the total and the date. If approval cannot be obtained in time, the correct outcome is a report of options, not a guess.

## Evidence of completion

A tracker whose every field is current. If that evidence cannot be produced or checked independently, treat the task as not done, however fluent the summary sounds.

## Worked example

Illustrative, not a transcript. Situation: a reading streak starts on Friday 8 January 2027 with a 4-minute daily minimum and a weekly review. The skill's job here: Use this when fields chosen in week one must fit month six.

- **Input you send Tomo:** "Design generated tracker fields that stay useful. I am giving you: Goal; Fields; Update source; Review cadence. Constraints: start/review date Friday 8 January 2027, and check in at the agreed cadence only, and pause immediately if I say pause. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back. The hard gate here: fields nobody updates must not happen without your explicit approval.
- **Output you should get back:** A tracker whose every field is current. In this example that means a weekly review note: kept, shrunk or dropped, with the evidence, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** a streak that stays "alive" because misses were quietly forgiven after the fact.

## Failure modes and recovery

- **Oversized start:** the daily minimum is set for your best day, so normal days fail. Recovery: shrink to a bad-day size; consistency beats intensity here.
- **Check-in fatigue:** messages arrive at the wrong time and get ignored. Recovery: move timing, cut frequency, or change proof format before quitting the goal.
- **Memory error compounding:** the agent remembers the wrong target/cadence and every check-in repeats it. Recovery: read-back at setup and correct immediately, in the same thread.
- **Gate bypass:** fields nobody updates happens before you approve, because the thread sounded agreeable. Recovery: restate the gate as a standing rule ("a vague sounds-good is not approval"), undo what can be undone immediately, and require approval naming the item, recipient and total/date next time.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: a tracker whose every field is current.
- [ ] The tally matches the proof you actually sent, misses included.
- [ ] The remembered target/cadence read back exactly as agreed.
- [ ] The read-back matches your inputs exactly: Goal; Fields; Update source.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Accountability is opt-in and revocable; pausing check-ins must be one message, no argument.
- Proof photos/screenshots are cropped/redacted so they do not leak balances, addresses or other people.
- STOP/START/HELP controls texting; disconnect Google/Health integrations you stop using.

## Capability grounding

This skill relies on generated trackers in the companion app (workout trackers, budgets, habit streaks, meal logs, savings goals) that adapt over time (documented); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: public API/MCP/SDK, exact model identity, message caps, Android app and WhatsApp channel are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Limits and NOT VERIFIED

Tracker adaptation rules are NOT VERIFIED. Exact messaging limits, free-tier caps, Android/WhatsApp availability, any public API/MCP, and booking/shopping/phone-call abilities were NOT VERIFIED in official sources checked 2026-12-25; Tomo is not medical or therapeutic care. Where this page and official sources conflict, the official source wins; see [sources](../../sources.md) and [pricing and limits](../../pricing-and-limits.md).
