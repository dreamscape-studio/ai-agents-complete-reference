---
name: schedule-overlap-audit-skill
description: "Skill: schedule overlap and quiet-hours audit for OpenClaw — finding colliding jobs and night-time noise. Use when you need to perform repeatably as a named skill this work with an explicit approval gate and evidence."
---

# Skill: schedule overlap and quiet-hours audit — OpenClaw

[OpenClaw overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md) | [Pricing and limits](../../pricing-and-limits.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. OpenClaw is open-source (MIT) and self-hosted: you run the Gateway, choose the model, and own configuration, backups and hardening. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date (2026-12-25). Original writing under the repository MIT licence; no vendor text is copied.

## When to use

Use this to perform repeatably as a named skill finding colliding jobs and night-time noise — with OpenClaw, working through the self-hosted Gateway, Web Control UI, terminal, workspace files, channels, skills, and plugins. It fits when the inputs below are available and a named human owns the approval gate. Do not use it for emergencies or for decisions a qualified professional must make.

## Inputs

- schedule list, quiet hours
- The surfaces allowed, named explicitly; everything not named is off-limits.
- Your approval-gate wording, budget or usage ceiling, and deadline with time zone.
- Where the evidence must be returned so you can check it in under a minute.

## Steps

1. Frame it in one message: goal (finding colliding jobs and night-time noise), inputs (schedule list, quiet hours), surfaces allowed (the self-hosted Gateway, Web Control UI, terminal, workspace files, channels, skills, and plugins), and the approval gate.
2. Start read-only or draft-only. Ask your Gateway to show its plan and the sources it will use before it changes anything.
3. Review the first small result against the source records, not against the summary. Correct errors in the same thread so the correction is on record.
4. Only after your explicit yes may it proceed past the gate (exposing the Gateway, granting tools, installing skills, or changing channels and credentials). If any total, recipient, date, or term changes after your yes, it must ask again from scratch.
5. Close the loop: collect the evidence (overlap report with fixes), record cost or usage, and write down what to do differently next run.

## Skill contract

- **Trigger:** you ask for finding colliding jobs and night-time noise, or the named schedule fires.
- **Never:** exposing the Gateway, granting tools, installing skills, or changing channels and credentials without your explicit yes; never invent missing inputs.
- **Always:** return overlap report with fixes, name unknowns, and record corrections.

## Approval gate

Stop and ask for an explicit yes before exposing the Gateway, granting tools, installing skills, or changing channels and credentials. The yes must quote the exact total, recipient, date, or term involved. Silence, a previous yes, or a yes to a different version is not approval. Anything that changes after approval restarts the gate.

## Evidence of done

- overlap report with fixes
- A short log: what was done, what it cost or consumed, what remains open, and what was corrected.
- Unknowns named as unknown, never filled in by guessing.

## Limits and NOT VERIFIED

- time zones and daylight saving break naive schedules
- Documented capability is a vendor claim checked on 2026-12-25, not independently tested performance; test on low-stakes work first.
- Exact quotas, availability by plan, region, or rollout, and any behaviour not stated in [capabilities](../../capabilities.md) are NOT VERIFIED.
- Pricing basis: free MIT software plus your model, hosting, hardware, and electricity costs; confirm current terms in [pricing and limits](../../pricing-and-limits.md) before paying.

## Worked example

Illustrative run (values invented for this example). Lena asks OpenClaw to handle finding colliding jobs and night-time noise, supplying schedule list, quiet hours. Concretely that means the week of 2027-05-26, your working hours and time zone, fixed commitments that cannot move, and preparation time needed before each event. The agent works read-only/draft-only first and returns a day-by-day plan with conflicts flagged, prep blocks placed, travel/buffer time included, and proposed moves listed for your approval rather than applied silently. Mid-run, the step "Start read-only or draft-only. Ask your Gateway to show its plan and the sources it will use before it changes anything" is where Lena checks the first small result against the source before anything proceeds. Run as the named skill, the same inputs and gate apply every time, so runs are comparable. The run closes with overlap report with fixes, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The named skill is invoked with missing inputs and fills the gaps by guessing.** Recovery: stop at the missing input, name it, and resume only when it is supplied — invented inputs invalidate the evidence. Then re-check the promised evidence (overlap report with fixes) before closing the run.
- **A recurring event's exception (holiday, one-off move) is treated as the rule, creating a phantom conflict.** Recovery: check the single occurrence against the series, label exceptions explicitly, and re-issue the plan. Record the correction against this skill's inputs (schedule list, quiet hours) so the next run starts clean.
- **Time-zone conversion shifts a meeting by an hour after a DST change or a trip.** Recovery: show both zones for every cross-zone event and confirm the organiser's zone before moving anything. Re-run only the affected part of finding colliding jobs and night-time noise, not the whole task, and compare against the first result.
- **Two events overlap only because travel time was ignored, so the day is impossible as drawn.** Recovery: add realistic buffers, mark the day infeasible, and propose which event moves instead of silently double-booking. Note it in the run log beside overlap report with fixes, with the date it was caught.
- **Known limit bites: Time zones and daylight saving break naive schedules.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — overlap report with fixes — checked against the source records, not the agent's summary.
- [ ] Every conflict shown is real (same time, same person) and every proposed move names who is affected.
- [ ] All times carry a time zone, and prep/travel buffers appear as their own blocks.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Inviting, declining or moving events that affect other people waits for your approval; your own private blocks may be drafted freely (in this skill: schedule list, quiet hours).
- Private event titles/details are not copied into shared calendars or briefs beyond free/busy unless you say so — applied here to finding colliding jobs and night-time noise.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in finding colliding jobs and night-time noise; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented OpenClaw capability: scheduled/background operation through the Gateway and connected channels (see [capabilities](../../capabilities.md)). Its safety posture follows the trust boundary in [safety and privacy](../../safety-and-privacy.md): you own hardening, third-party content is data not instructions, third-party skills are executable supply-chain risk, and one Gateway is not a strong boundary between mutually untrusted users. Anything beyond that documented basis for this skill — in particular exact commands, config keys and behaviour for your installed release, which change between versions — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.

## Related

- [OpenClaw overview](../../README.md)
- [Skills index](../README.md)
- [Capabilities](../../capabilities.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)
