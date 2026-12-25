---
name: caddy-pet-care-routine-coordination
description: Pet care routine coordination with Caddy in iMessage, RCS or WhatsApp, with approval before sensitive actions.
---

# Pet care routine coordination

> Unofficial original material for using Caddy, checked 2026-12-25. Documented capabilities only; anything beyond official pages is marked NOT VERIFIED. See [../../sources.md](../../sources.md).

## Scenario

Feeding, vet, medication across household. You text Caddy instead of copying details between apps.

## What good looks like

A reply containing reminders to whoever is on duty, with anything uncertain flagged rather than guessed.

## What to include

Pet routine agreed in group, plus who may be contacted and what must never happen without your yes.

## What can go wrong

Double-dosing because two people were reminded. The fix is boring and effective: read the confirmation, compare with the source, then approve.

## Next step

If this works twice on low-stakes items, widen the scope one tool or one alert rule at a time; disconnect anything unused.

## Worked example

Concrete case: a vaccination booster due the week of 12 January, pet passport and last vaccination record to take along. The request that works here is one complete message, not a drip of corrections:

> "Task: Pet care routine coordination. Details: Pet routine agreed in group, plus who may be contacted and what must never happen without your yes. Concrete situation: a vaccination booster due the week of 12 January, pet passport and last vaccination record to take along. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Caddy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. The finished artefact you should be holding is: A reply containing reminders to whoever is on duty, with anything uncertain flagged rather than guessed. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **This skill's own watch-out — double-dosing because two people were reminded.** Recovery: pause before acting, go back to the primary source named in this skill, and re-approve the corrected version rather than improvising.
- **Prep instructions (fasting, stopping a supplement, bringing a form) are invented or half-remembered instead of sourced.** Recovery: take prep rules only from the provider's own message or leaflet, and confirm anything ambiguous with the clinic or pharmacy directly.
- **A reminder fires at the appointment time rather than early enough to act on, so the prep window is already missed.** Recovery: set the reminder at the last moment the prep can still start, with the prep itself in the reminder text.
- **Symptoms or results are interpreted by the agent as if it were a clinician.** Recovery: treat output as logistics only; diagnosis, dosage changes and worrying symptoms go to a qualified professional or emergency service.

## Verification checklist

- [ ] Done-evidence exists and is stored outside the thread: A reply containing reminders to whoever is on duty, with anything uncertain flagged rather than guessed.
- [ ] Every constraint in the request (Pet routine agreed in group, plus who may be contacted and what must never happen without your yes) is visibly respected in the result, not just acknowledged.
- [ ] Prep instructions match the provider's own wording, including times.
- [ ] The reminder fires early enough to complete the prep, tested once before it matters.
- [ ] Nothing was sent, booked, paid, cancelled or shared beyond what was explicitly approved.

## Safety boundaries

- This is scheduling and reminders, not medical advice: no diagnosis, no dosage decisions, no interpretation of results.
- Health details are shared on a need-to-know basis only, and never in a group thread.
- Medication names and doses are copied from the label or prescription, never reconstructed from memory.
- Caddy sees threads that include Caddy, not unrelated conversations; connected-app data is not pulled into group chats.

## Documented capabilities used here

This skill rests on documented Caddy behaviour: reminders, proactive check-ins and approval before sensitive actions in iMessage, RCS or WhatsApp. See [Caddy capabilities](../../capabilities.md) for the full documented set and [Caddy safety and privacy](../../safety-and-privacy.md) for the boundaries summarised above. Vendor claims were reported, not independently tested, when checked on 2026-12-25. NOT VERIFIED for this skill: WhatsApp versus iMessage/RCS availability by region and carrier; whether every named integration is available to every account; and beta behaviour staying stable between runs; and the reliability of this exact workflow end-to-end, which only a low-stakes first run on your own case can establish.
