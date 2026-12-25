---
name: town-timezone-meeting-planning
description: Plan meetings across time zones with explicit offsets and daylight-saving checks. Use with Town, the work-focused assistant (one Townie per user).
---

# Town skill: Timezone Meeting Planning

[Town overview](../../README.md) | [All Town skills](../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

> Unofficial original reference (MIT), checked 2026-12-25. Town capabilities below are documented claims, not independently tested performance; unconfirmed items are marked NOT VERIFIED. Official sources win on conflict: see [sources](../../sources.md).

## Purpose
Plan meetings across time zones with explicit offsets and daylight-saving checks. Town is a hosted, work-focused personal assistant: each user has one named assistant (a Townie) with its own @town.com email address, connected to mail, calendar and work tools under permissions you set. This skill assumes that model; it does not assume consumer-errand features, self-hosting (not documented), or native Android/Windows apps (NOT VERIFIED from official pages checked 2026-12-25).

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

Illustrative, not a transcript. Situation: your team lead can only meet on Monday 18 January 2027, and the invite must state the time zone explicitly. The skill's job here: Plan meetings across time zones with explicit offsets and daylight-saving checks.

- **Input you send your Townie:** "Plan meetings across time zones with explicit offsets and daylight-saving checks. Constraints: deadline Monday 18 January 2027, and do not move or shorten any existing commitment without asking me first. Report back with evidence I can check, not just a summary."
- **What happens:** You send the brief by web chat or email to your Townie, naming allowed sources; the Townie drafts first, you check names/dates/totals against the source, approve the exact artefact, and only then does anything get sent or written.
- **Output you should get back:** A calendar event with attendees, time zone and location/link that all parties can see, plus a one-line note of what remains open. Anything less is a claim, not evidence.
- **What would make it wrong:** an invite at the right clock time in the wrong time zone, discovered on the day.

## Failure modes and recovery

- **Buffer erosion:** back-to-back bookings leave no travel or preparation time. Recovery: state hard exclusions and buffers as constraints, not preferences.
- **Deadline silence:** nothing is heard until the deadline itself. Recovery: schedule the bad-news checkpoint early enough to still act.
- **Silent move:** an existing commitment involving other people is moved to make room. Recovery: conflicts are reported, never resolved by moving others without asking.

## Verification checklist

- [ ] You hold a calendar event with attendees, time zone and location/link that all parties can see, checked at the source rather than trusted from the summary.
- [ ] The event shows the correct date, time zone, attendees and location/link in the calendar itself.
- [ ] No existing commitment was moved or shortened to fit it.
- [ ] Names, dates, amounts and recipients in the output match your brief for Monday 18 January 2027 exactly.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Calendar details of other people (titles, locations) are not shared beyond what scheduling needs; busy/free is enough.
- Do not accept or decline invitations in someone else's name without their explicit instruction.
- Your Townie works inside connected mail, calendar and tools under permissions you set; widen them deliberately, not by default.

## Capability grounding

This skill relies on viewing calendars, checking availability, and scheduling/managing meetings (documented); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: per-task credit cost is not published in sources checked, so the exact cost of this skill is NOT VERIFIED; credits refill monthly and do not roll over. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Done when
The outcome exists in the source system (sent mail, calendar event, filed document, updated ticket), you have seen evidence you can verify in under a minute, and any follow-up has an owner and a date.
