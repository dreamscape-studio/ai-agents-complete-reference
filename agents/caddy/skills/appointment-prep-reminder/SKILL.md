---
name: caddy-appointment-prep-reminder
description: Appointment prep reminder with Caddy in iMessage, RCS or WhatsApp, with approval before sensitive actions.
---

# Appointment prep reminder

> Unofficial original material for using Caddy, checked 2026-12-25. Documented capabilities only; anything beyond official pages is marked NOT VERIFIED. See [../../sources.md](../../sources.md).

## When this helps

Use this when forms, documents or fasting before an appointment. The win is not speed alone; it is that the detail stops living only in a thread you must remember to re-read.

## What to give Caddy

Provide appointment plus prep requirements. One text with the outcome, the window and the constraint beats five fragments sent over an hour.

## Expected result

Caddy should return a prep reminder timed before, not at, the appointment. Check names, dates, timezones and totals before you approve anything that sends, invites or spends.

## Watch out

The main failure mode is prep instructions invented rather than sourced. If the reply is ambiguous, ask Caddy to restate what it will do before it does it.

## Try this text

"Handle appointment prep reminder: use appointment plus prep requirements; show me a prep reminder timed before, not at, the appointment before any sending, inviting or ordering."

## Worked example

Concrete case: a fasting blood test at 08:30 on Tuesday, nothing but water after 22:00 Monday, referral letter and insurance card to bring. The request that works here is one complete message, not a drip of corrections:

> "Task: Appointment prep reminder. Details: appointment plus prep requirements. Concrete situation: a fasting blood test at 08:30 on Tuesday, nothing but water after 22:00 Monday, referral letter and insurance card to bring. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Caddy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. The finished artefact you should be holding is: a prep reminder timed before, not at, the appointment. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **This skill's own watch-out — prep instructions invented rather than sourced.** Recovery: pause before acting, go back to the primary source named in this skill, and re-approve the corrected version rather than improvising.
- **Prep instructions (fasting, stopping a supplement, bringing a form) are invented or half-remembered instead of sourced.** Recovery: take prep rules only from the provider's own message or leaflet, and confirm anything ambiguous with the clinic or pharmacy directly.
- **A reminder fires at the appointment time rather than early enough to act on, so the prep window is already missed.** Recovery: set the reminder at the last moment the prep can still start, with the prep itself in the reminder text.
- **Symptoms or results are interpreted by the agent as if it were a clinician.** Recovery: treat output as logistics only; diagnosis, dosage changes and worrying symptoms go to a qualified professional or emergency service.

## Verification checklist

- [ ] Done-evidence exists and is stored outside the thread: a prep reminder timed before, not at, the appointment.
- [ ] Every constraint in the request (appointment plus prep requirements) is visibly respected in the result, not just acknowledged.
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
