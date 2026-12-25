---
name: szn-auditing-monitoring-noise
description: Audit monitoring noise and retune watches with szn. Use when alerts outnumber actions and attention is draining. Approval-gated, evidence-checked, unofficial reference.
---

# Audit monitoring noise and retune watches

[szn overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference (MIT, original writing), checked 2026-12-25. Not affiliated with szn or its maker. Documented claims are not independently tested performance; unconfirmed items are marked NOT VERIFIED.

## When to use this

Use this when alerts outnumber actions and attention is draining. Grounding: szn is documented as an early-preview, invitation-gated, messaging-first representative (initially iMessage) with its own name, email address and phone number, meant to contact third parties by phone, email and text and to help with scheduling, bookings, purchases, follow-ups and monitoring.

## Inputs you provide

- Active watches
- Alert log
- Action log
- Material-change definitions
- The deadline or review date, with time zone stated explicitly
- What must never happen without your explicit approval

## Steps

1. Write the inputs above in one place first; do not drip-feed corrections after work has started.
2. Work the core step: Score each watch, retune definitions, and retire watches that never change decisions.
3. Have szn read back its understanding — names, dates, amounts and recipients — before any outward step, and correct it in the same thread or record.
4. Pause at the approval gate below, decide on the exact item shown, then let the final step proceed.
5. Check the evidence below against the source (the business, calendar, account or document itself), not against the summary, and log the outcome where you keep your own records.

## Approval gate

The following must not happen without your explicit approval: adding watches during the audit. A vague "sounds good" is not approval; approval names the item, the recipient and, where money or time is committed, the total and the date. If approval cannot be obtained in time, the correct outcome is a report of options, not a guess.

## Evidence of completion

A watch list with material-to-noise ratios. If that evidence cannot be produced or checked independently, treat the task as not done, however fluent the summary sounds.

## Worked example

Illustrative, not a transcript. Situation: 3 alerts about a price watch arrived this week and none changed a decision. The skill's job here: Use this when alerts outnumber actions and attention is draining.

- **Input you send szn:** "Audit monitoring noise and retune watches. I am giving you: Active watches; Alert log; Action log; Material-change definitions. Constraints: deadline Monday 18 January 2027, and alert me about material changes only; never act on an alert without my approval. Report back with evidence I can check, not just a summary."
- **What happens:** You state the goal, constraints and approval point in the thread; szn reads back names, dates and amounts before any outward step, and pauses at the approval gate for your explicit yes. The hard gate here: adding watches during the audit must not happen without your explicit approval.
- **Output you should get back:** A watch list with material-to-noise ratios. In this example that means a watch list with material-change definitions and review dates, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** daily "no change" noise, or silence on the one change that mattered.

## Failure modes and recovery

- **Missed change:** the watch checks too rarely or the source changed shape. Recovery: state check frequency and its limits; reliability in preview is NOT VERIFIED, so critical deadlines keep a human backup.
- **Secondary-source claim:** a blog or summary is treated as proof. Recovery: triangulate to the primary source (official page, document, statement) before acting.
- **Stale watch:** the task ended but monitoring continues, collecting data and attention. Recovery: every watch gets an expiry/review date.
- **Gate bypass:** adding watches during the audit happens before you approve, because the thread sounded agreeable. Recovery: restate the gate as a standing rule ("a vague sounds-good is not approval"), undo what can be undone immediately, and require approval naming the item, recipient and total/date next time.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: a watch list with material-to-noise ratios.
- [ ] A sampled alert traces to the source change it claims.
- [ ] Material-change definitions are written down and match what actually alerted.
- [ ] The read-back matches your inputs exactly: Active watches; Alert log; Action log.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Monitoring other people without their knowledge is out of bounds; watch tasks, prices and deadlines, not persons.
- Alerts must not carry secrets or sensitive detail into lock-screen notifications.
- szn acts as your representative with its own name, email and phone number; recipients must never be misled about who is contacting them.

## Capability grounding

This skill relies on scheduling, calendar handling, trip planning/booking, group-plan coordination, follow-ups and monitoring (documented in site reporting); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: monitoring frequency and reliability during early preview are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Limits and NOT VERIFIED

Watch reliability is NOT VERIFIED; noise tuning cannot fix missed changes. Pricing, country eligibility, usage caps and spending/approval rules were NOT VERIFIED in sources checked 2026-12-25, and the iMessage connection method is not publicly documented; treat any capability not visible in your account as unavailable, not as a soft yes. Where this page and official sources conflict, the official source wins; see [sources](../../sources.md) and [pricing and limits](../../pricing-and-limits.md).
