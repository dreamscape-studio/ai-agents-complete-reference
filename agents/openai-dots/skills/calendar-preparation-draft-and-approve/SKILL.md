---
name: calendar-preparation-draft-and-approve
description: "Calendar Preparation Draft And Approve skill."
---

# Calendar preparation — draft and approve

[OpenAI dots reference](../../README.md) | [Skills index](../README.md)

> Unofficial, original guidance for OpenAI dots, checked 2026-12-25. Product
> behaviour can change; where this page and official sources conflict, the
> official source wins. Unconfirmed product details are marked NOT VERIFIED.

## Purpose

Produce drafts that wait for your sign-off for calendar preparation with your dot. The dot works from your connected calendar, watches for meetings that need an agenda, brief, or follow-up, and keeps you in control of inviting people or moving meetings. This skill uses documented dots behaviour only: connected apps, scheduled checks, Activity review, Custom Rules, and approval before consequential action.

## Procedure

1. Give the dot your template or a past example you approved, plus the facts from your connected calendar.
2. Ask for the draft plus a short note on choices it made and facts it could not confirm.
3. Review names, amounts, dates, and recipients against the source evidence shown.
4. Approve, edit, or reject in the task; your edits teach the dot your standard for calendar preparation.
5. Only after explicit approval may the dot proceed to inviting people or moving meetings; approval covers that instance only.

## Approval boundary

Drafting is free; inviting people or moving meetings always waits for explicit approval naming the recipient and content.

## Verification

Check the final sent/published version matches the approved draft; ask the dot to confirm with a link or copy.

## Skill notes

- Name: `calendar-preparation-draft-and-approve`
- Surface: ChatGPT dot (desktop, web, or mobile); Slack where connected
- Keep the first run small; widen scope only after reviewing evidence in Activity.

## Worked example

Illustrative run (values invented for this example). Jonas asks OpenAI dots to handle produce drafts that wait for your sign-off for calendar preparation with your dot, supplying the week of 2027-02-14, your working hours and time zone, fixed commitments that cannot move, and preparation time needed before each event. The agent works read-only/draft-only first and returns a day-by-day plan with conflicts flagged, prep blocks placed, travel/buffer time included, and proposed moves listed for your approval rather than applied silently. Mid-run, the step "Ask for the draft plus a short note on choices it made and facts it could not confirm" is where Jonas checks the first small result against the source before anything proceeds. The draft waits; nothing consequential happens until the exact text/figures are approved. The run closes with check the final sent/published version matches the approved draft; ask the dot to confirm with a link or copy, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **A recurring event's exception (holiday, one-off move) is treated as the rule, creating a phantom conflict.** Recovery: check the single occurrence against the series, label exceptions explicitly, and re-issue the plan. Note it in the run log beside check the final sent/published version matches the approved draft; ask the dot to confirm with a link or copy, with the date it was caught.
- **Time-zone conversion shifts a meeting by an hour after a DST change or a trip.** Recovery: show both zones for every cross-zone event and confirm the organiser's zone before moving anything. Then re-check the promised evidence (check the final sent/published version matches the approved draft; ask the dot to confirm with a link or copy) before closing the run.
- **Two events overlap only because travel time was ignored, so the day is impossible as drawn.** Recovery: add realistic buffers, mark the day infeasible, and propose which event moves instead of silently double-booking. Record the correction against this skill's inputs (the week of 2027-02-14, your working hours and time zone, fixed commitments that cannot move, and preparation time needed before each event) so the next run starts clean.
- **The approved draft is edited after approval and the edited version is what gets sent.** Recovery: diff sent vs approved; any post-approval change restarts the approval gate from scratch. Re-run only the affected part of produce drafts that wait for your sign-off for calendar preparation with your dot, not the whole task, and compare against the first result.
- **Known limit bites: Drafting is free; inviting people or moving meetings always waits for explicit approval naming the recipient and content.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — check the final sent/published version matches the approved draft; ask the dot to confirm with a link or copy — checked against the source records, not the agent's summary.
- [ ] Every conflict shown is real (same time, same person) and every proposed move names who is affected.
- [ ] All times carry a time zone, and prep/travel buffers appear as their own blocks.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Inviting, declining or moving events that affect other people waits for your approval; your own private blocks may be drafted freely (in this skill: the week of 2027-02-14, your working hours and time zone, fixed commitments that cannot move, and preparation time needed before each event).
- Private event titles/details are not copied into shared calendars or briefs beyond free/busy unless you say so — applied here to produce drafts that wait for your sign-off for calendar preparation with your dot.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in produce drafts that wait for your sign-off for calendar preparation with your dot; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented OpenAI dots capability: connected apps through plugins, scheduled checks and Activity review (see [capabilities](../../capabilities.md)). Its safety posture follows the documented control stack in [safety and privacy](../../safety-and-privacy.md): review in Activity, Custom Rules, auto-review, and never pasting passwords or codes into the conversation (secure sign-in fills saved passwords without exposing them to the model). Anything beyond that documented basis for this skill — in particular exact quotas, the unpublished deeper-work allowance, plan/region rollout and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.
