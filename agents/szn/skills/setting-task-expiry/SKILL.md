---
name: szn-setting-task-expiry
description: Set task expiry so stale delegation dies with szn. Use when an old instruction executes after circumstances changed. Approval-gated, evidence-checked, unofficial reference.
---

# Set task expiry so stale delegation dies

[szn overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference (MIT, original writing), checked 2026-12-25. Not affiliated with szn or its maker. Documented claims are not independently tested performance; unconfirmed items are marked NOT VERIFIED.

## When to use this

Use this when an old instruction executes after circumstances changed. Grounding: szn is documented as an early-preview, invitation-gated, messaging-first representative (initially iMessage) with its own name, email address and phone number, meant to contact third parties by phone, email and text and to help with scheduling, bookings, purchases, follow-ups and monitoring.

## Inputs you provide

- Task
- Expiry date
- Renewal wording
- Stale-action risks
- The deadline or review date, with time zone stated explicitly
- What must never happen without your explicit approval

## Steps

1. Write the inputs above in one place first; do not drip-feed corrections after work has started.
2. Work the core step: Attach an expiry to every open task and require fresh approval to renew.
3. Have szn read back its understanding — names, dates, amounts and recipients — before any outward step, and correct it in the same thread or record.
4. Pause at the approval gate below, decide on the exact item shown, then let the final step proceed.
5. Check the evidence below against the source (the business, calendar, account or document itself), not against the summary, and log the outcome where you keep your own records.

## Approval gate

The following must not happen without your explicit approval: executing an expired instruction. A vague "sounds good" is not approval; approval names the item, the recipient and, where money or time is committed, the total and the date. If approval cannot be obtained in time, the correct outcome is a report of options, not a guess.

## Evidence of completion

An open-task list with expiry dates. If that evidence cannot be produced or checked independently, treat the task as not done, however fluent the summary sounds.

## Worked example

Illustrative, not a transcript. Situation: you are preparing to leave the service and need exported records exported before Thursday 21 January 2027. The skill's job here: Use this when an old instruction executes after circumstances changed.

- **Input you send szn:** "Set task expiry so stale delegation dies. I am giving you: Task; Expiry date; Renewal wording; Stale-action risks. Constraints: deadline Thursday 21 January 2027, and do not delete or export anything beyond the scope I named without asking first. Report back with evidence I can check, not just a summary."
- **What happens:** You state the goal, constraints and approval point in the thread; szn reads back names, dates and amounts before any outward step, and pauses at the approval gate for your explicit yes. The hard gate here: executing an expired instruction must not happen without your explicit approval.
- **Output you should get back:** An open-task list with expiry dates. In this example that means an export file you have opened and spot-checked, stored outside the service, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** "Deleted" with no record of scope, while copies remain in threads or backups (NOT VERIFIED either way).

## Failure modes and recovery

- **Partial deletion:** the visible record is deleted but thread copies or exports remain. Recovery: define deletion scope (task, account, thread, export) before asking, and record what was confirmed.
- **Export that will not open:** the export is a proprietary dump you cannot read. Recovery: export early, open it, and check the fields you would actually need after leaving.
- **Memory drift:** a stale preference silently overrides your current instruction. Recovery: audit stored preferences on a cadence and correct them explicitly, in writing.
- **Gate bypass:** executing an expired instruction happens before you approve, because the thread sounded agreeable. Recovery: restate the gate as a standing rule ("a vague sounds-good is not approval"), undo what can be undone immediately, and require approval naming the item, recipient and total/date next time.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: an open-task list with expiry dates.
- [ ] The export opens and contains the records you sampled for.
- [ ] The deletion record names scope and date, and a spot-check finds the items gone.
- [ ] The read-back matches your inputs exactly: Task; Expiry date; Renewal wording.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Other people's messages and data are not yours to export, share or delete on their behalf.
- Keep your own copies of confirmations and records; do not let the service be the only copy.
- Call recordings, transcripts, messages and task history are retained until task/account deletion (documented); share accordingly.

## Capability grounding

This skill relies on a messaging-first representative (initially iMessage) with its own name, email address and phone number (documented); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: memory controls, retention scope and backup deletion are NOT VERIFIED in official sources checked. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Limits and NOT VERIFIED

Expiry enforcement is NOT VERIFIED; your weekly digest is the enforcement. Pricing, country eligibility, usage caps and spending/approval rules were NOT VERIFIED in sources checked 2026-12-25, and the iMessage connection method is not publicly documented; treat any capability not visible in your account as unavailable, not as a soft yes. Where this page and official sources conflict, the official source wins; see [sources](../../sources.md) and [pricing and limits](../../pricing-and-limits.md).
