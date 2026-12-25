---
name: caddy-travel-itinerary-from-scattered-emails
description: Travel itinerary from scattered emails with Caddy in iMessage, RCS or WhatsApp, with approval before sensitive actions.
---

# Travel itinerary from scattered emails

> Unofficial original material for using Caddy, checked 2026-12-25. Documented capabilities only; anything beyond official pages is marked NOT VERIFIED. See [../../sources.md](../../sources.md).

## Scenario

Flights, hotel and tickets in separate mails. You text Caddy instead of copying details between apps.

## What good looks like

A reply containing one ordered itinerary with times and references, with anything uncertain flagged rather than guessed.

## What to include

The booking emails, plus who may be contacted and what must never happen without your yes.

## What can go wrong

Old confirmation superseded by a change email. The fix is boring and effective: read the confirmation, compare with the source, then approve.

## Next step

If this works twice on low-stakes items, widen the scope one tool or one alert rule at a time; disconnect anything unused.

## Worked example

Concrete case: an inbox with 34 unread messages where only two need replies today: a landlord about a leak and a client approving a quote. The request that works here is one complete message, not a drip of corrections:

> "Task: Travel itinerary from scattered emails. Details: The booking emails, plus who may be contacted and what must never happen without your yes. Concrete situation: an inbox with 34 unread messages where only two need replies today: a landlord about a leak and a client approving a quote. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Caddy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. The finished artefact you should be holding is: A reply containing one ordered itinerary with times and references, with anything uncertain flagged rather than guessed. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **This skill's own watch-out — old confirmation superseded by a change email.** Recovery: pause before acting, go back to the primary source named in this skill, and re-approve the corrected version rather than improvising.
- **Times are quoted in the wrong timezone or the connection is legal on paper but impossible with luggage and a child.** Recovery: restate every leg in local time with the transfer margin spelled out, and re-plan around the slowest traveller.
- **A price or availability figure from search results is treated as bookable and has moved by the time of payment.** Recovery: re-check the live fare or room at the provider before paying, and treat any change as a new decision.
- **Documents, medication or chargers end up in checked baggage or left at home because packing was planned from memory.** Recovery: pack against a written list two days out, with documents and medication in hand luggage, checked off physically.

## Verification checklist

- [ ] Done-evidence exists and is stored outside the thread: A reply containing one ordered itinerary with times and references, with anything uncertain flagged rather than guessed.
- [ ] Every constraint in the request (The booking emails, plus who may be contacted and what must never happen without your yes) is visibly respected in the result, not just acknowledged.
- [ ] Every time is stated with its timezone and the connection margin is realistic.
- [ ] Booking references and cancellation terms are saved outside the thread.
- [ ] Nothing was sent, booked, paid, cancelled or shared beyond what was explicitly approved.

## Safety boundaries

- Passport, visa and entry requirements are verified at the official source for the exact nationality and dates; an agent summary is not authority.
- Nothing non-refundable is booked on an unapproved itinerary; cancellation terms are read before payment, not after.
- Live location, hotel room numbers and full itineraries are not shared beyond the people travelling.
- Caddy sees threads that include Caddy, not unrelated conversations; connected-app data is not pulled into group chats.

## Documented capabilities used here

This skill rests on documented Caddy behaviour: important email alerts and inbox triage with reply drafts. See [Caddy capabilities](../../capabilities.md) for the full documented set and [Caddy safety and privacy](../../safety-and-privacy.md) for the boundaries summarised above. Vendor claims were reported, not independently tested, when checked on 2026-12-25. NOT VERIFIED for this skill: WhatsApp versus iMessage/RCS availability by region and carrier; whether every named integration is available to every account; and beta behaviour staying stable between runs; and the reliability of this exact workflow end-to-end, which only a low-stakes first run on your own case can establish.
