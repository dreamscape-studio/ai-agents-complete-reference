---
name: ask-proxy-sleep-and-feeding-schedules
description: Sleep and feeding schedules with Ask Proxy, the SMS personal agent that anticipates needs. Use for tracking infant sleep/feeding rhythms in conversation.
---

# Ask Proxy — Sleep and feeding schedules

[Category index](../README.md) | [Ask Proxy overview](../../README.md) | [Sources](../../sources.md)

> Original community material for Ask Proxy, checked 2026-12-25. Unofficial; not affiliated with Peacock Parent, Inc. Vendor claims are reported, not independently tested. NOT VERIFIED means unconfirmed from official/public sources on the check date.

## Focus
Tracking infant sleep/feeding rhythms in conversation.

## Use it when
- The need is real and dated, not hypothetical: Ask Proxy is documented as a text-first assistant that anticipates needs and replies with one clear next step, so a concrete situation gets a concrete answer.
- You can state constraints in one short text, voice memo, screenshot or photo — the documented input types — rather than expecting it to scan your email or other messages, which the vendor says it does not do.
- A proactive nudge would help: give the date and the lead time you want, because thinking ahead is the product's stated purpose.

## Inputs to include
age, current pattern, caregiver handoffs, paediatric guidance received

## What good output looks like
a simple schedule and what to watch next. If the reply is a long generic list, text back asking for the single best next step for your profile, budget and deadline — that one-step style is the documented promise.

## Steps
1. Send the request as one text (or voice memo/photo) with the inputs above and the date that matters.
2. Ask explicitly for the lead time of any proactive follow-up, for example a week before a birthday or two days before a trip.
3. Check facts that cost money or affect safety — prices, hours, deadlines, medical or legal points — at the primary source.
4. Act, then tell Ask Proxy what you decided so its remembered context stays accurate.
5. If nudges are too frequent, too late or off-topic, say so in plain words and restate the cadence you want.

## Watch out
follow your clinician on feeding and safe sleep

## Worked example

Concrete case: a vet vaccination booster due the week of 12 January, pet passport and last vaccination record to take along. The request that works here is one complete message, not a drip of corrections:

> "Task: Tracking infant sleep/feeding rhythms in conversation. Details: age, current pattern, caregiver handoffs, paediatric guidance received. Concrete situation: a vet vaccination booster due the week of 12 January, pet passport and last vaccination record to take along. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Ask Proxy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. The finished artefact you should be holding is: a simple schedule and what to watch next. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **This skill's own watch-out — follow your clinician on feeding and safe sleep.** Recovery: pause before acting, go back to the primary source named in this skill, and re-approve the corrected version rather than improvising.
- **Prep instructions (fasting, stopping a supplement, bringing a form) are invented or half-remembered instead of sourced.** Recovery: take prep rules only from the provider's own message or leaflet, and confirm anything ambiguous with the clinic or pharmacy directly.
- **A reminder fires at the appointment time rather than early enough to act on, so the prep window is already missed.** Recovery: set the reminder at the last moment the prep can still start, with the prep itself in the reminder text.
- **Symptoms or results are interpreted by the agent as if it were a clinician.** Recovery: treat output as logistics only; diagnosis, dosage changes and worrying symptoms go to a qualified professional or emergency service.

## Verification checklist

- [ ] Done-evidence exists and is stored outside the thread: a simple schedule and what to watch next.
- [ ] Every constraint in the request (age, current pattern, caregiver handoffs, paediatric guidance received) is visibly respected in the result, not just acknowledged.
- [ ] Prep instructions match the provider's own wording, including times.
- [ ] The reminder fires early enough to complete the prep, tested once before it matters.
- [ ] Nothing was sent, booked, paid, cancelled or shared beyond what was explicitly approved.

## Safety boundaries

- This is scheduling and reminders, not medical advice: no diagnosis, no dosage decisions, no interpretation of results.
- Health details are shared on a need-to-know basis only, and never in a group thread.
- Medication names and doses are copied from the label or prescription, never reconstructed from memory.
- Ask Proxy is documented as advice and nudges, not execution: you perform every booking, purchase and message to another person yourself.

## Documented capabilities used here

This skill rests on documented Ask Proxy behaviour: recurring texts on a cadence you set. See [Ask Proxy capabilities](../../capabilities.md) for the full documented set and [Ask Proxy safety and privacy](../../safety-and-privacy.md) for the boundaries summarised above. Vendor claims were reported, not independently tested, when checked on 2026-12-25. NOT VERIFIED for this skill: booking, purchasing, paying bills or messaging other people on your behalf; shared household accounts; languages beyond English; calendar write access; and data retention/deletion mechanics; and the reliability of this exact workflow end-to-end, which only a low-stakes first run on your own case can establish.
