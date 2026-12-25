---
name: town-credit-budgeting
description: Budget Town credits across briefings, triage and research when per-task credit cost is not published. Use with Town, the work-focused assistant (one Townie per user).
---

# Town skill: Credit Budgeting

[Town overview](../../README.md) | [All Town skills](../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

> Unofficial original reference (MIT), checked 2026-12-25. Town capabilities below are documented claims, not independently tested performance; unconfirmed items are marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## Purpose
Budget Town credits across briefings, triage and research when per-task credit cost is not published. Town is a hosted, work-focused personal assistant: each user has one named assistant (a Townie) with its own @town.com email address, connected to mail, calendar and work tools under permissions you set. This skill assumes that model; it does not assume consumer-errand features, self-hosting (not documented), or native Android/Windows apps (NOT VERIFIED from official pages checked 2026-12-25).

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

Illustrative, not a transcript. Situation: your monthly credit pool must cover briefings, triage and research until Monday 18 January 2027, and per-task cost is not published. The skill's job here: Budget Town credits across briefings, triage and research when per-task credit cost is not published.

- **Input you send your Townie:** "Budget Town credits across briefings, triage and research when per-task credit cost is not published. Constraints: deadline Monday 18 January 2027, and stay inside the credit allocation we set and warn me before any run likely to exceed it. Report back with evidence I can check, not just a summary."
- **What happens:** You send the brief by web chat or email to your Townie, naming allowed sources; the Townie drafts first, you check names/dates/totals against the source, approve the exact artefact, and only then does anything get sent or written.
- **Output you should get back:** A written allocation (what gets credits first, what waits) dated Monday 18 January 2027, plus a one-line note of what remains open. Anything less is a claim, not evidence.
- **What would make it wrong:** "Plenty of credits left" with no usage record behind it, discovered empty mid-month.

## Failure modes and recovery

- **Unpublished unit cost:** you cannot budget precisely because per-task credit cost is not published. Recovery: budget by scope and frequency instead, measure after the first week, and keep a reserve for deadline work.
- **Early-month burn:** thoroughness early leaves nothing for end-of-month deadlines; credits refill monthly and do not roll over. Recovery: cap routine scope, batch low-value work weekly, review the allocation mid-month.
- **Plan-gate surprise:** a routine or trigger type needs a higher plan than you are on. Recovery: check plan gates before designing the workflow around them.

## Verification checklist

- [ ] You hold a written allocation (what gets credits first, what waits) dated Monday 18 January 2027, checked at the source rather than trusted from the summary.
- [ ] Plan gates for the routines/triggers you rely on are confirmed on your current plan.
- [ ] The usage note matches what actually ran in the sampled period.
- [ ] Names, dates, amounts and recipients in the output match your brief for Monday 18 January 2027 exactly.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Credit spend is real spend: set a monthly ceiling that includes plan price, top-ups and overages.
- Do not widen a routine's scope to "use up" credits; unused credits expiring is cheaper than wrong output.
- Keep confirmations and exports outside Town so you can leave or survive a shutdown.

## Capability grounding

This skill relies on a hosted work assistant (one Townie per user, with its own @town.com email) connected to mail, calendar and work tools under permissions you set (documented); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: per-task credit cost is not published in sources checked, so the exact cost of this skill is NOT VERIFIED; credits refill monthly and do not roll over. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Done when
The outcome exists in the source system (sent mail, calendar event, filed document, updated ticket), you have seen evidence you can verify in under a minute, and any follow-up has an owner and a date.
