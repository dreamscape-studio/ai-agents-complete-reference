---
name: caddy-workout-plan-nudges-from-calendar-gaps
description: Workout plan nudges from calendar gaps with Caddy in iMessage, RCS or WhatsApp, with approval before sensitive actions.
---

# Workout plan nudges from calendar gaps

> Unofficial original material for using Caddy, checked 2026-12-25. Documented capabilities only; anything beyond official pages is marked NOT VERIFIED. See [../../sources.md](../../sources.md).

## The problem

Exercise squeezed out by meetings is exactly the scattered-information problem Caddy is documented to address: calendars and conversations turned into actionable items.

## Setup

Start in your private Caddy thread unless everyone affected is in the group. Have preferred times and weekly target ready; connect a tool only if the task truly needs its data.

## Workflow

1. State the outcome in one sentence.
2. Add constraints and the approval gate.
3. Review sessions proposed in gaps, not auto-booked.
4. Approve, edit, or stop — silence is not approval.

## Failure mode

Guard against ignoring rest days or injury constraints. Beta behaviour varies; verify the first few runs against the source.

## Done when

You can point to sessions proposed in gaps, not auto-booked and confirm it matches the source material.

## Worked example

Concrete case: a 45-minute slot to place between Tuesday 10:00 and Thursday 16:00 Berlin time, avoiding the 15:30 school run, deadline Friday 17:00. The request that works here is one complete message, not a drip of corrections:

> "Task: Workout plan nudges from calendar gaps. Details: Start in your private Caddy thread unless everyone affected is in the group. Have preferred times and weekly; connect a tool only if the task truly needs its data. Concrete situation: a 45-minute slot to place between Tuesday 10:00 and Thursday 16:00 Berlin time, avoiding the 15:30 school run, deadline Friday 17:00. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Caddy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. It follows the skill's own sequence — in particular: review sessions proposed in gaps, not auto-booked. The finished artefact you should be holding is: You can point to sessions proposed in gaps, not auto-booked and confirm it matches the source material. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **This skill's own watch-out — guard against ignoring rest days or injury constraints. Beta behaviour varies; verify the first few runs against the source.** Recovery: pause before acting, go back to the primary source named in this skill, and re-approve the corrected version rather than improvising.
- **Prep instructions (fasting, stopping a supplement, bringing a form) are invented or half-remembered instead of sourced.** Recovery: take prep rules only from the provider's own message or leaflet, and confirm anything ambiguous with the clinic or pharmacy directly.
- **A reminder fires at the appointment time rather than early enough to act on, so the prep window is already missed.** Recovery: set the reminder at the last moment the prep can still start, with the prep itself in the reminder text.
- **Symptoms or results are interpreted by the agent as if it were a clinician.** Recovery: treat output as logistics only; diagnosis, dosage changes and worrying symptoms go to a qualified professional or emergency service.

## Verification checklist

- [ ] Done-evidence exists and is stored outside the thread: You can point to sessions proposed in gaps, not auto-booked and confirm it matches the source material.
- [ ] Every constraint in the request (Start in your private Caddy thread unless everyone affected is in the group. Have preferred times and weekly; connect a tool only if the task truly needs its data) is visibly respected in the result, not just acknowledged.
- [ ] Prep instructions match the provider's own wording, including times.
- [ ] The reminder fires early enough to complete the prep, tested once before it matters.
- [ ] Nothing was sent, booked, paid, cancelled or shared beyond what was explicitly approved.

## Safety boundaries

- This is scheduling and reminders, not medical advice: no diagnosis, no dosage decisions, no interpretation of results.
- Health details are shared on a need-to-know basis only, and never in a group thread.
- Medication names and doses are copied from the label or prescription, never reconstructed from memory.
- Caddy sees threads that include Caddy, not unrelated conversations; connected-app data is not pulled into group chats.

## Documented capabilities used here

This skill rests on documented Caddy behaviour: calendar and scheduling, plus reminders with context attached. See [Caddy capabilities](../../capabilities.md) for the full documented set and [Caddy safety and privacy](../../safety-and-privacy.md) for the boundaries summarised above. Vendor claims were reported, not independently tested, when checked on 2026-12-25. NOT VERIFIED for this skill: WhatsApp versus iMessage/RCS availability by region and carrier; whether every named integration is available to every account; and beta behaviour staying stable between runs; and the reliability of this exact workflow end-to-end, which only a low-stakes first run on your own case can establish.
