---
name: tomo-memory-correction-protocol
description: Correct Tomo memory with a verification loop with Tomo. Use when a wrong fact repeats across check-ins. Approval-gated, evidence-checked, unofficial reference.
---

# Correct Tomo memory with a verification loop

[Tomo overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference (MIT, original writing), checked 2026-12-25. Not affiliated with Tomo or its maker. Documented claims are not independently tested performance; unconfirmed items are marked NOT VERIFIED.

## When to use this

Use this when a wrong fact repeats across check-ins. Grounding: Tomo is documented as a text-first personal assistant (iMessage/texts plus a companion iOS app) with goal memory, proactive check-ins, reminders, group chats, calendar/email connections, Notion/Drive/Airtable named as integrations, web search, video watching, photo editing, Apple Health with explicit consent, and generated goal trackers.

## Inputs you provide

- Wrong fact
- Correct fact
- Read-back request
- The deadline or review date, with time zone stated explicitly
- What must never happen without your explicit approval

## Steps

1. Write the inputs above in one place first; do not drip-feed corrections after work has started.
2. Work the core step: Correct explicitly, request read-back, and watch three check-ins.
3. Have Tomo read back its understanding — names, dates, amounts and recipients — before any outward step, and correct it in the same thread or record.
4. Pause at the approval gate below, decide on the exact item shown, then let the final step proceed.
5. Check the evidence below against the source (the business, calendar, account or document itself), not against the summary, and log the outcome where you keep your own records.

## Approval gate

The following must not happen without your explicit approval: vague corrections that leave the error alive. A vague "sounds good" is not approval; approval names the item, the recipient and, where money or time is committed, the total and the date. If approval cannot be obtained in time, the correct outcome is a report of options, not a guess.

## Evidence of completion

A read-back without the error. If that evidence cannot be produced or checked independently, treat the task as not done, however fluent the summary sounds.

## Worked example

Illustrative, not a transcript. Situation: stored preferences now holds 12 items from the last month and you want the sensitive ones gone by Monday 18 January 2027. The skill's job here: Use this when a wrong fact repeats across check-ins.

- **Input you send Tomo:** "Correct Tomo memory with a verification loop. I am giving you: Wrong fact; Correct fact; Read-back request. Constraints: deadline Monday 18 January 2027, and do not delete or export anything beyond the scope I named without asking first. Report back with evidence I can check, not just a summary."
- **What happens:** You text Tomo the goal in one message; Tomo repeats back what it understood and what it will remember, you correct anything wrong immediately, and you agree the check-in cadence and the proof you will send back. The hard gate here: vague corrections that leave the error alive must not happen without your explicit approval.
- **Output you should get back:** A read-back without the error. In this example that means an export file you have opened and spot-checked, stored outside the service, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** "Deleted" with no record of scope, while copies remain in threads or backups (NOT VERIFIED either way).

## Failure modes and recovery

- **Partial deletion:** the visible record is deleted but thread copies or exports remain. Recovery: define deletion scope (task, account, thread, export) before asking, and record what was confirmed.
- **Export that will not open:** the export is a proprietary dump you cannot read. Recovery: export early, open it, and check the fields you would actually need after leaving.
- **Memory drift:** a stale preference silently overrides your current instruction. Recovery: audit stored preferences on a cadence and correct them explicitly, in writing.
- **Gate bypass:** vague corrections that leave the error alive happens before you approve, because the thread sounded agreeable. Recovery: restate the gate as a standing rule ("a vague sounds-good is not approval"), undo what can be undone immediately, and require approval naming the item, recipient and total/date next time.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: a read-back without the error.
- [ ] The deletion record names scope and date, and a spot-check finds the items gone.
- [ ] Corrected preferences read back exactly as you stated them.
- [ ] The read-back matches your inputs exactly: Wrong fact; Correct fact; Read-back request.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Other people's messages and data are not yours to export, share or delete on their behalf.
- Keep your own copies of confirmations and records; do not let the service be the only copy.
- STOP/START/HELP controls texting; disconnect Google/Health integrations you stop using.

## Capability grounding

This skill relies on goal memory: learning goals and carrying context across conversations (documented); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: public API/MCP/SDK, exact model identity, message caps, Android app and WhatsApp channel are NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Limits and NOT VERIFIED

Memory mistakes are possible; verification is the control. Exact messaging limits, free-tier caps, Android/WhatsApp availability, any public API/MCP, and booking/shopping/phone-call abilities were NOT VERIFIED in official sources checked 2026-12-25; Tomo is not medical or therapeutic care. Where this page and official sources conflict, the official source wins; see [sources](../../sources.md) and [pricing and limits](../../pricing-and-limits.md).
