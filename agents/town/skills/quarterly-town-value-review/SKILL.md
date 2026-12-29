---
name: town-quarterly-town-value-review
description: "Review Town's value quarterly: time saved, credits spent, errors, keep/downgrade/cancel. Use with Town, the work-focused assistant (one Townie per user)."
---

# Town skill: Quarterly Town Value Review

[Town overview](../../README.md) | [All Town skills](../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

> Unofficial original reference (MIT), checked 2026-12-25. Town capabilities below are documented claims, not independently tested performance; unconfirmed items are marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## Purpose
Review Town's value quarterly: time saved, credits spent, errors, keep/downgrade/cancel. Town is a hosted, work-focused personal assistant: each user has one named assistant (a Townie) with its own @town.com email address, connected to mail, calendar and work tools under permissions you set. This skill assumes that model; it does not assume consumer-errand features, self-hosting (not documented), or native Android/Windows apps (NOT VERIFIED from official pages checked 2026-12-25).

## Inputs to give your Townie
- The goal in one sentence, plus the deadline and time zone.
- Which sources it may use for this task (mail, calendar, Drive, Slack, GitHub, Linear, CRM or web) and which it must not touch.
- Your approval gate: what it may finish alone, what needs your explicit yes, what is never allowed.
- A credit-aware scope: how thorough to be, given per-task credit cost is not published in sources checked.

## Procedure
1. **Frame it.** Send the brief by web chat or by emailing your Townie; cc'ing the Townie is the natural route when other people are already on a thread.
2. **Draft first.** Ask for the proposed output (draft, invite, label set, summary) before any send, booking or write to a connected tool.
3. **Check evidence.** Verify names, dates, totals and recipients against the source mail/calendar/document, not against the Townie's summary of it.
4. **Approve narrowly.** Approve the exact artefact shown; a changed recipient, time or amount needs a fresh approval.
5. **Close the loop.** Ask what was done, what it cost in credits if reported, and what remains open; file the confirmation outside Town.

## Town-specific notes
- Plan gates matter here: daily routines are limited on Starter (2 custom daily routines), all trigger types and unlimited custom routines need Pro or above, assistant-to-assistant collaboration is Pro and above, and person-research lookups have monthly caps by plan. Confirm your plan covers the step you are delegating: see [pricing and limits](../../pricing-and-limits.md).
- Credits refill monthly and do not roll over, so end-of-month thoroughness and start-of-month restraint are both rational.
- Town says training is off by default and claims SOC 2 Type II; treat both as vendor claims and still keep secrets, one-time codes and passwords out of chat.

## Failure modes and fixes
- **Confident but wrong summary:** demand source links/quotes and re-check one claim at random each week.
- **Overreach:** tighten the standing rule in writing and ask the Townie to repeat it back before the next run.
- **Credit surprise:** shrink scope, batch requests, move low-value work to a weekly routine, or review the plan tier.
- **Stale learning:** correct contacts/priorities/style explicitly; learned preferences drift as your role changes.

## Worked example

Illustrative, not a transcript. Situation: your weekly review are tested on Saturday 30 January 2027 when a task arrives that is almost, but not quite, inside what you pre-approved. The skill's job here: Review Town's value quarterly: time saved, credits spent, errors, keep/downgrade/cancel.

- **Input you send your Townie:** "Review Town's value quarterly: time saved, credits spent, errors, keep/downgrade/cancel. Constraints: deadline Saturday 30 January 2027, and apply the written rule as written; flag exceptions instead of deciding them yourself. Report back with evidence I can check, not just a summary."
- **What happens:** You send the brief by web chat or email to your Townie, naming allowed sources; the Townie drafts first, you check names/dates/totals against the source, approve the exact artefact, and only then does anything get sent or written.
- **Output you should get back:** The written rule, dated, with one example of what it allows and one of what it stops, plus a one-line note of what remains open. Anything less is a claim, not evidence.
- **What would make it wrong:** a rule so vague ("use your judgment") that every outcome can be justified after the fact.

## Failure modes and recovery

- **Stale rule:** your circumstances changed but the rule still reflects last quarter. Recovery: review on a cadence and after any incident; edit the written rule, not just your memory of it.
- **Vague approval:** casual agreement in chat is treated as a yes to spend, send or book. Recovery: define an approval phrase that names the item, recipient and total/date, and cannot be confused with conversation.
- **Rule without a test:** the rule is written but never exercised on an ambiguous or impossible request. Recovery: pilot it on low stakes, including one request that should be refused.

## Verification checklist

- [ ] You hold the written rule, dated, with one example of what it allows and one of what it stops, checked at the source rather than trusted from the summary.
- [ ] The written rule matches what the agent reads back when asked.
- [ ] A sampled past decision was actually governed by the rule, not rationalised after.
- [ ] Names, dates, amounts and recipients in the output match your brief for Saturday 30 January 2027 exactly.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- A stop/pause instruction takes effect immediately, including for tasks already queued.
- Boundaries written during calm moments bind during urgent ones; urgency is not an override.
- Your Townie works inside connected mail, calendar and tools under permissions you set; widen them deliberately, not by default.

## Capability grounding

This skill relies on a hosted work assistant (one Townie per user, with its own @town.com email) connected to mail, calendar and work tools under permissions you set (documented); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: training-off and SOC 2 Type II are vendor claims, not independently verified here; per-task credit cost is NOT VERIFIED. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Done when
The outcome exists in the source system (sent mail, calendar event, filed document, updated ticket), you have seen evidence you can verify in under a minute, and any follow-up has an owner and a date.
