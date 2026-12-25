---
name: pally-meeting-prep
description: Prepare for a meeting from email, calendar, Drive, Docs and Notion context. Use with Pally over messaging, with approval gates and evidence.
---

# Pally skill — Meeting Preparation from Connected Tools

[Pally overview](../../README.md) | [Skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../../sources.md).

## When to use

Prepare for a meeting from email, calendar, Drive, Docs and Notion context. Reach for this when the task recurs or when money, other people or a deadline are involved; for a one-off trivial ask, a plain message is enough.

## Before you start

- Decide the approval gate: what Pally may do alone, what needs your explicit yes, and what is never allowed.
- Gather the facts only you hold: dates, budget ceiling, names, confirmation numbers.
- Pick the channel where the task, its approval and its evidence will all live.

## Steps

1. Give the meeting, attendees and the decision you need from it.
2. Ask for the last thread, open commitments and relevant documents, linked.
3. Request three questions you should ask and one risk to raise.
4. Forbid messaging attendees as part of prep unless you approve the text.

## Message to send

```text
Please handle this: Prepare for a meeting from email, calendar, Drive, Docs and Notion context. Constraints: [dates, budget ceiling, people who may be contacted]. Ask me before paying, booking, cancelling or sending anything in my name. When done, send evidence I can check in under a minute. If you cannot, report what blocked you instead of guessing.
```

## Pally-specific note

Web bookings and purchases are documented with confirmation for unapproved actions. Keep that gate explicit in every instruction: totals, fees, cancellation terms and evidence before any payment.

## Evidence of done

A one-screen prep with links, commitments and questions. If the evidence cannot be checked against a source outside the chat, treat the task as unfinished.

## Pitfalls

- Prep that contacts attendees unasked turns research into representation.
- Approving a summary instead of exact totals, recipients and terms.
- Scattering one task across channels until its state is unclear.


## Worked example

Illustrative run (values invented for this example). Karim asks Pally to handle prepare for a meeting from email, calendar, Drive, Docs and Notion context, supplying the week of 2027-04-10, your working hours and time zone, fixed commitments that cannot move, and preparation time needed before each event. The agent works read-only/draft-only first and returns a day-by-day plan with conflicts flagged, prep blocks placed, travel/buffer time included, and proposed moves listed for your approval rather than applied silently. Mid-run, the step "Ask for the last thread, open commitments and relevant documents, linked" is where Karim checks the first small result against the source before anything proceeds. The run stays small and checkable; scope widens only after this evidence is reviewed. The run closes with one-screen prep with links, commitments and questions, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **A recurring event's exception (holiday, one-off move) is treated as the rule, creating a phantom conflict.** Recovery: check the single occurrence against the series, label exceptions explicitly, and re-issue the plan. Record the correction against this skill's inputs (the week of 2027-04-10, your working hours and time zone, fixed commitments that cannot move, and preparation time needed before each event) so the next run starts clean.
- **The task is run once, works, and is then trusted at larger scope without re-checking.** Recovery: widen scope in one step at a time, re-verifying evidence at each step before trusting the next. Re-run only the affected part of prepare for a meeting from email, calendar, Drive, Docs and Notion context, not the whole task, and compare against the first result.
- **Time-zone conversion shifts a meeting by an hour after a DST change or a trip.** Recovery: show both zones for every cross-zone event and confirm the organiser's zone before moving anything. Note it in the run log beside one-screen prep with links, commitments and questions, with the date it was caught.
- **Two events overlap only because travel time was ignored, so the day is impossible as drawn.** Recovery: add realistic buffers, mark the day infeasible, and propose which event moves instead of silently double-booking. Then re-check the promised evidence (one-screen prep with links, commitments and questions) before closing the run.
- **Known limit bites: Prep that contacts attendees unasked turns research into representation.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — one-screen prep with links, commitments and questions — checked against the source records, not the agent's summary.
- [ ] Every conflict shown is real (same time, same person) and every proposed move names who is affected.
- [ ] All times carry a time zone, and prep/travel buffers appear as their own blocks.
- [ ] Each of the 4 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Inviting, declining or moving events that affect other people waits for your approval; your own private blocks may be drafted freely (in this skill: the week of 2027-04-10, your working hours and time zone, fixed commitments that cannot move, and preparation time needed before each event).
- Private event titles/details are not copied into shared calendars or briefs beyond free/busy unless you say so — applied here to prepare for a meeting from email, calendar, Drive, Docs and Notion context.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in prepare for a meeting from email, calendar, Drive, Docs and Notion context; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented Pally capability: morning briefs, tasks and reminders, and calendar-aware meeting preparation over messaging (see [capabilities](../../capabilities.md)). Its safety posture follows the rules in [safety and privacy](../../safety-and-privacy.md): approval gates, least privilege, no secrets in chat, verify evidence against the source, and treat third-party content as data not orders; note the documented training/evaluation use unless you opt out (Google data excluded from generalised training). Anything beyond that documented basis for this skill — in particular the unpublished numerical usage limit and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
