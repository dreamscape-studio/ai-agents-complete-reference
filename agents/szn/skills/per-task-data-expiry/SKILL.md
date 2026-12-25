---
name: szn-per-task-data-expiry
description: Set per-task data expiry for sensitive tasks with szn. Use when a sensitive task's details should not live forever. Approval-gated, evidence-checked, unofficial reference.
---

# Set per-task data expiry for sensitive tasks

[szn overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference (MIT, original writing), checked 2026-12-25. Not affiliated with szn or its maker. Documented claims are not independently tested performance; unconfirmed items are marked NOT VERIFIED.

## When to use this

Use this when a sensitive task's details should not live forever. Grounding: szn is documented as an early-preview, invitation-gated, messaging-first representative (initially iMessage) with its own name, email address and phone number, meant to contact third parties by phone, email and text and to help with scheduling, bookings, purchases, follow-ups and monitoring.

## Inputs you provide

- Task sensitivity
- Retention need
- Deletion date
- Evidence to keep
- The deadline or review date, with time zone stated explicitly
- What must never happen without your explicit approval

## Steps

1. Write the inputs above in one place first; do not drip-feed corrections after work has started.
2. Work the core step: Set a deletion date at task creation and delete details when evidence is safely archived.
3. Have szn read back its understanding — names, dates, amounts and recipients — before any outward step, and correct it in the same thread or record.
4. Pause at the approval gate below, decide on the exact item shown, then let the final step proceed.
5. Check the evidence below against the source (the business, calendar, account or document itself), not against the summary, and log the outcome where you keep your own records.

## Approval gate

The following must not happen without your explicit approval: keeping sensitive details for convenience. A vague "sounds good" is not approval; approval names the item, the recipient and, where money or time is committed, the total and the date. If approval cannot be obtained in time, the correct outcome is a report of options, not a guess.

## Evidence of completion

A deletion record dated after evidence archiving. If that evidence cannot be produced or checked independently, treat the task as not done, however fluent the summary sounds.

## Worked example

Illustrative, not a transcript. Situation: a stored preference about a group thread is wrong and keeps skewing new tasks. The skill's job here: Use this when a sensitive task's details should not live forever.

- **Input you send szn:** "Set per-task data expiry for sensitive tasks. I am giving you: Task sensitivity; Retention need; Deletion date; Evidence to keep. Constraints: deadline Friday 8 January 2027, and do not delete or export anything beyond the scope I named without asking first. Report back with evidence I can check, not just a summary."
- **What happens:** You state the goal, constraints and approval point in the thread; szn reads back names, dates and amounts before any outward step, and pauses at the approval gate for your explicit yes. The hard gate here: keeping sensitive details for convenience must not happen without your explicit approval.
- **Output you should get back:** A deletion record dated after evidence archiving. In this example that means a deletion record naming what was deleted, when, and what was kept and why, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** "Deleted" with no record of scope, while copies remain in threads or backups (NOT VERIFIED either way).

## Failure modes and recovery

- **Export that will not open:** the export is a proprietary dump you cannot read. Recovery: export early, open it, and check the fields you would actually need after leaving.
- **Memory drift:** a stale preference silently overrides your current instruction. Recovery: audit stored preferences on a cadence and correct them explicitly, in writing.
- **Wrong-person data:** facts about someone else are stored as if they were yours. Recovery: separate whose data it is before storing, especially from group threads.
- **Gate bypass:** keeping sensitive details for convenience happens before you approve, because the thread sounded agreeable. Recovery: restate the gate as a standing rule ("a vague sounds-good is not approval"), undo what can be undone immediately, and require approval naming the item, recipient and total/date next time.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: a deletion record dated after evidence archiving.
- [ ] The export opens and contains the records you sampled for.
- [ ] The deletion record names scope and date, and a spot-check finds the items gone.
- [ ] The read-back matches your inputs exactly: Task sensitivity; Retention need; Deletion date.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Keep your own copies of confirmations and records; do not let the service be the only copy.
- Sensitive categories (health, finances, identity documents) get the shortest retention you can set.
- szn acts as your representative with its own name, email and phone number; recipients must never be misled about who is contacting them.

## Capability grounding

This skill relies on a messaging-first representative (initially iMessage) with its own name, email address and phone number (documented); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: memory controls, retention scope and backup deletion are NOT VERIFIED in official sources checked. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Limits and NOT VERIFIED

Deletion from backups is NOT VERIFIED; minimise what enters the thread. Pricing, country eligibility, usage caps and spending/approval rules were NOT VERIFIED in sources checked 2026-12-25, and the iMessage connection method is not publicly documented; treat any capability not visible in your account as unavailable, not as a soft yes. Where this page and official sources conflict, the official source wins; see [sources](../../sources.md) and [pricing and limits](../../pricing-and-limits.md).
