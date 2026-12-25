---
name: calendar-preparation-scoping-brief
description: "Calendar Preparation Scoping Brief skill."
---

# Calendar preparation — scoping brief

[OpenAI dots reference](../../README.md) | [Skills index](../README.md)

> Unofficial, original guidance for OpenAI dots, checked 2026-12-25. Product
> behaviour can change; where this page and official sources conflict, the
> official source wins. Unconfirmed product details are marked NOT VERIFIED.

## Purpose

Write the delegation brief before any work starts for calendar preparation with your dot. The dot works from your connected calendar, watches for meetings that need an agenda, brief, or follow-up, and keeps you in control of inviting people or moving meetings. This skill uses documented dots behaviour only: connected apps, scheduled checks, Activity review, Custom Rules, and approval before consequential action.

## Procedure

1. State the outcome for calendar preparation in one sentence and what evidence proves it is done.
2. List exactly which sources in your connected calendar the dot may read, and which it may change.
3. Set the approval line in Custom Rules: draft freely, ask before inviting people or moving meetings.
4. Ask for a first small deliverable from meetings that need an agenda, brief, or follow-up and review it in Activity before widening scope.
5. Record the brief where you can reuse it; correct scope in the affected task, not in general chat.

## Approval boundary

No external action is authorised by a scoping brief. Approval to draft is not approval to send, spend, delete, or share.

## Verification

Re-read the brief as a stranger: could the dot tell what to ignore, when to stop, and what to bring back? If not, tighten it.

## Skill notes

- Name: `calendar-preparation-scoping-brief`
- Surface: ChatGPT dot (desktop, web, or mobile); Slack where connected
- Keep the first run small; widen scope only after reviewing evidence in Activity.

## Worked example

Illustrative run (values invented for this example). Sofia asks OpenAI dots to handle write the delegation brief before any work starts for calendar preparation with your dot, supplying the week of 2027-05-08, your working hours and time zone, fixed commitments that cannot move, and preparation time needed before each event. The agent works read-only/draft-only first and returns a day-by-day plan with conflicts flagged, prep blocks placed, travel/buffer time included, and proposed moves listed for your approval rather than applied silently. Mid-run, the step "List exactly which sources in your connected calendar the dot may read, and which it may change" is where Sofia checks the first small result against the source before anything proceeds. The brief itself is the deliverable here: scope, exclusions and the approval gate, before any execution. The run closes with re-read the brief as a stranger: could the dot tell what to ignore, when to stop, and what to bring back?, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **A recurring event's exception (holiday, one-off move) is treated as the rule, creating a phantom conflict.** Recovery: check the single occurrence against the series, label exceptions explicitly, and re-issue the plan. Re-run only the affected part of write the delegation brief before any work starts for calendar preparation with your dot, not the whole task, and compare against the first result.
- **Time-zone conversion shifts a meeting by an hour after a DST change or a trip.** Recovery: show both zones for every cross-zone event and confirm the organiser's zone before moving anything. Note it in the run log beside re-read the brief as a stranger: could the dot tell what to ignore, when to stop, and what to bring back?, with the date it was caught.
- **The brief scopes the work so broadly that the first run touches surfaces you never meant to include.** Recovery: cut the brief to the smallest useful scope, list excluded surfaces explicitly, and widen only after a reviewed first run. Then re-check the promised evidence (re-read the brief as a stranger: could the dot tell what to ignore, when to stop, and what to bring back?) before closing the run.
- **Two events overlap only because travel time was ignored, so the day is impossible as drawn.** Recovery: add realistic buffers, mark the day infeasible, and propose which event moves instead of silently double-booking. Record the correction against this skill's inputs (the week of 2027-05-08, your working hours and time zone, fixed commitments that cannot move, and preparation time needed before each event) so the next run starts clean.
- **Known limit bites: No external action is authorised by a scoping brief.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — re-read the brief as a stranger: could the dot tell what to ignore, when to stop, and what to bring back? — checked against the source records, not the agent's summary.
- [ ] Every conflict shown is real (same time, same person) and every proposed move names who is affected.
- [ ] All times carry a time zone, and prep/travel buffers appear as their own blocks.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Inviting, declining or moving events that affect other people waits for your approval; your own private blocks may be drafted freely (in this skill: the week of 2027-05-08, your working hours and time zone, fixed commitments that cannot move, and preparation time needed before each event).
- Private event titles/details are not copied into shared calendars or briefs beyond free/busy unless you say so — applied here to write the delegation brief before any work starts for calendar preparation with your dot.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in write the delegation brief before any work starts for calendar preparation with your dot; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented OpenAI dots capability: connected apps through plugins, scheduled checks and Activity review (see [capabilities](../../capabilities.md)). Its safety posture follows the documented control stack in [safety and privacy](../../safety-and-privacy.md): review in Activity, Custom Rules, auto-review, and never pasting passwords or codes into the conversation (secure sign-in fills saved passwords without exposing them to the model). Anything beyond that documented basis for this skill — in particular exact quotas, the unpublished deeper-work allowance, plan/region rollout and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
