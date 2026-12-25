---
name: calendar-preparation-evidence-pack
description: "Calendar Preparation Evidence Pack skill."
---

# Calendar preparation — evidence pack

[OpenAI dots reference](../../README.md) | [Skills index](../README.md)

> Unofficial, original guidance for OpenAI dots, checked 2026-12-25. Product
> behaviour can change; where this page and official sources conflict, the
> official source wins. Unconfirmed product details are marked NOT VERIFIED.

## Purpose

Assemble an auditable evidence pack before a decision for calendar preparation with your dot. The dot works from your connected calendar, watches for meetings that need an agenda, brief, or follow-up, and keeps you in control of inviting people or moving meetings. This skill uses documented dots behaviour only: connected apps, scheduled checks, Activity review, Custom Rules, and approval before consequential action.

## Procedure

1. Ask the dot to gather the relevant records from your connected calendar about meetings that need an agenda, brief, or follow-up, with links to each source.
2. Require a table: claim, source, date, and confidence; flag anything inferred rather than observed.
3. Ask what evidence would change the conclusion, and whether the dot looked for it.
4. Review the pack in Activity; open at least the load-bearing sources yourself.
5. Save the pack with the decision so a later reviewer can retrace it.

## Approval boundary

Evidence gathering is read-only. Acting on the evidence — especially inviting people or moving meetings — needs separate approval.

## Verification

Spot-check two claims against their sources. If either fails, send the pack back with the correction in the task.

## Skill notes

- Name: `calendar-preparation-evidence-pack`
- Surface: ChatGPT dot (desktop, web, or mobile); Slack where connected
- Keep the first run small; widen scope only after reviewing evidence in Activity.

## Worked example

Illustrative run (values invented for this example). Maya asks OpenAI dots to handle assemble an auditable evidence pack before a decision for calendar preparation with your dot, supplying the week of 2027-03-09, your working hours and time zone, fixed commitments that cannot move, and preparation time needed before each event. The agent works read-only/draft-only first and returns a day-by-day plan with conflicts flagged, prep blocks placed, travel/buffer time included, and proposed moves listed for your approval rather than applied silently. Mid-run, the step "Require a table: claim, source, date, and confidence; flag anything inferred rather than observed" is where Maya checks the first small result against the source before anything proceeds. The pack is assembled so the outcome can be checked in under a minute, sources first. The run closes with spot-check two claims against their sources, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The pack proves activity (screenshots, logs) but not the outcome that matters.** Recovery: rebuild the pack around the outcome evidence first, with activity logs as supporting material only. Then re-check the promised evidence (spot-check two claims against their sources) before closing the run.
- **A recurring event's exception (holiday, one-off move) is treated as the rule, creating a phantom conflict.** Recovery: check the single occurrence against the series, label exceptions explicitly, and re-issue the plan. Record the correction against this skill's inputs (the week of 2027-03-09, your working hours and time zone, fixed commitments that cannot move, and preparation time needed before each event) so the next run starts clean.
- **Time-zone conversion shifts a meeting by an hour after a DST change or a trip.** Recovery: show both zones for every cross-zone event and confirm the organiser's zone before moving anything. Re-run only the affected part of assemble an auditable evidence pack before a decision for calendar preparation with your dot, not the whole task, and compare against the first result.
- **Two events overlap only because travel time was ignored, so the day is impossible as drawn.** Recovery: add realistic buffers, mark the day infeasible, and propose which event moves instead of silently double-booking. Note it in the run log beside spot-check two claims against their sources, with the date it was caught.
- **Known limit bites: Evidence gathering is read-only.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — spot-check two claims against their sources — checked against the source records, not the agent's summary.
- [ ] Every conflict shown is real (same time, same person) and every proposed move names who is affected.
- [ ] All times carry a time zone, and prep/travel buffers appear as their own blocks.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Inviting, declining or moving events that affect other people waits for your approval; your own private blocks may be drafted freely (in this skill: the week of 2027-03-09, your working hours and time zone, fixed commitments that cannot move, and preparation time needed before each event).
- Private event titles/details are not copied into shared calendars or briefs beyond free/busy unless you say so — applied here to assemble an auditable evidence pack before a decision for calendar preparation with your dot.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in assemble an auditable evidence pack before a decision for calendar preparation with your dot; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented OpenAI dots capability: connected apps through plugins, scheduled checks and Activity review (see [capabilities](../../capabilities.md)). Its safety posture follows the documented control stack in [safety and privacy](../../safety-and-privacy.md): review in Activity, Custom Rules, auto-review, and never pasting passwords or codes into the conversation (secure sign-in fills saved passwords without exposing them to the model). Anything beyond that documented basis for this skill — in particular exact quotas, the unpublished deeper-work allowance, plan/region rollout and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
