---
name: calendar-preparation-handoff-and-escalation
description: "Calendar Preparation Handoff And Escalation skill."
---

# Calendar preparation — handoff and escalation

[OpenAI dots reference](../../README.md) | [Skills index](../README.md)

> Unofficial, original guidance for OpenAI dots, checked 2026-12-25. Product
> behaviour can change; where this page and official sources conflict, the
> official source wins. Unconfirmed product details are marked NOT VERIFIED.

## Purpose

Define when the dot must stop and hand back to you for calendar preparation with your dot. The dot works from your connected calendar, watches for meetings that need an agenda, brief, or follow-up, and keeps you in control of inviting people or moving meetings. This skill uses documented dots behaviour only: connected apps, scheduled checks, Activity review, Custom Rules, and approval before consequential action.

## Procedure

1. List escalation triggers for calendar preparation: missing data, conflicting sources, a deadline at risk, or any step toward inviting people or moving meetings.
2. Tell the dot what a good escalation contains: what happened, options, recommendation, and what it has not done.
3. Set a response expectation: what the dot should do while waiting (pause, draft, or continue read-only work).
4. Test the path once with a deliberately ambiguous case and review the escalation quality.
5. Update Custom Rules from what you learn; rule changes need your approval.

## Approval boundary

Escalation is the safe failure mode. The dot must never resolve ambiguity by quietly choosing inviting people or moving meetings.

## Verification

Review the first real escalation: did it arrive early enough, with options, and without unauthorised action?

## Skill notes

- Name: `calendar-preparation-handoff-and-escalation`
- Surface: ChatGPT dot (desktop, web, or mobile); Slack where connected
- Keep the first run small; widen scope only after reviewing evidence in Activity.

## Worked example

Illustrative run (values invented for this example). Omar asks OpenAI dots to handle define when the dot must stop and hand back to you for calendar preparation with your dot, supplying the week of 2027-06-27, your working hours and time zone, fixed commitments that cannot move, and preparation time needed before each event. The agent works read-only/draft-only first and returns a day-by-day plan with conflicts flagged, prep blocks placed, travel/buffer time included, and proposed moves listed for your approval rather than applied silently. Mid-run, the step "Tell the dot what a good escalation contains: what happened, options, recommendation, and what it has not done" is where Omar checks the first small result against the source before anything proceeds. The handoff names the receiver, the open items and the exact decision being escalated. The run closes with review the first real escalation: did it arrive early enough, with options, and without unauthorised action?, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **A recurring event's exception (holiday, one-off move) is treated as the rule, creating a phantom conflict.** Recovery: check the single occurrence against the series, label exceptions explicitly, and re-issue the plan. Record the correction against this skill's inputs (the week of 2027-06-27, your working hours and time zone, fixed commitments that cannot move, and preparation time needed before each event) so the next run starts clean.
- **The handoff loses the open questions, so the receiver re-asks or guesses.** Recovery: hand over with open items, evidence links and the exact decision needed; guessing is reported, not hidden. Re-run only the affected part of define when the dot must stop and hand back to you for calendar preparation with your dot, not the whole task, and compare against the first result.
- **Time-zone conversion shifts a meeting by an hour after a DST change or a trip.** Recovery: show both zones for every cross-zone event and confirm the organiser's zone before moving anything. Note it in the run log beside review the first real escalation: did it arrive early enough, with options, and without unauthorised action?, with the date it was caught.
- **Two events overlap only because travel time was ignored, so the day is impossible as drawn.** Recovery: add realistic buffers, mark the day infeasible, and propose which event moves instead of silently double-booking. Then re-check the promised evidence (review the first real escalation: did it arrive early enough, with options, and without unauthorised action?) before closing the run.
- **Known limit bites: Escalation is the safe failure mode.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — review the first real escalation: did it arrive early enough, with options, and without unauthorised action? — checked against the source records, not the agent's summary.
- [ ] Every conflict shown is real (same time, same person) and every proposed move names who is affected.
- [ ] All times carry a time zone, and prep/travel buffers appear as their own blocks.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Inviting, declining or moving events that affect other people waits for your approval; your own private blocks may be drafted freely (in this skill: the week of 2027-06-27, your working hours and time zone, fixed commitments that cannot move, and preparation time needed before each event).
- Private event titles/details are not copied into shared calendars or briefs beyond free/busy unless you say so — applied here to define when the dot must stop and hand back to you for calendar preparation with your dot.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in define when the dot must stop and hand back to you for calendar preparation with your dot; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented OpenAI dots capability: connected apps through plugins, scheduled checks and Activity review (see [capabilities](../../capabilities.md)). Its safety posture follows the documented control stack in [safety and privacy](../../safety-and-privacy.md): review in Activity, Custom Rules, auto-review, and never pasting passwords or codes into the conversation (secure sign-in fills saved passwords without exposing them to the model). Anything beyond that documented basis for this skill — in particular exact quotas, the unpublished deeper-work allowance, plan/region rollout and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
