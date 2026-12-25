---
name: caddy-check-in-and-travel-day-nudges
description: Check-in and travel-day nudges with Caddy in iMessage, RCS or WhatsApp, with approval before sensitive actions.
---

# Check-in and travel-day nudges

> Unofficial original material for using Caddy, checked 2026-12-25. Documented capabilities only; anything beyond official pages is marked NOT VERIFIED. See [../../sources.md](../../sources.md).

## When this helps

Use this when flight or hotel check-in windows. The win is not speed alone; it is that the detail stops living only in a thread you must remember to re-read.

## What to give Caddy

Provide booking email or details. One text with the outcome, the window and the constraint beats five fragments sent over an hour.

## Expected result

Caddy should return a text when check-in opens, details ready to confirm. Check names, dates, timezones and totals before you approve anything that sends, invites or spends.

## Watch out

The main failure mode is acting on an old itinerary after a change. If the reply is ambiguous, ask Caddy to restate what it will do before it does it.

## Try this text

"Handle check-in and travel-day nudges: use booking email or details; show me a text when check-in opens, details ready to confirm before any sending, inviting or ordering."

## Worked example

Concrete case: two adults and a 6-year-old travelling Saturday 20 December to 27 December, one checked bag, arrival deadline 22:00. The request that works here is one complete message, not a drip of corrections:

> "Task: Check-in and travel-day nudges. Details: booking email or details. Concrete situation: two adults and a 6-year-old travelling Saturday 20 December to 27 December, one checked bag, arrival deadline 22:00. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Caddy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. The finished artefact you should be holding is: a text when check-in opens, details ready to confirm. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **This skill's own watch-out — acting on an old itinerary after a change.** Recovery: pause before acting, go back to the primary source named in this skill, and re-approve the corrected version rather than improvising.
- **Times are quoted in the wrong timezone or the connection is legal on paper but impossible with luggage and a child.** Recovery: restate every leg in local time with the transfer margin spelled out, and re-plan around the slowest traveller.
- **A price or availability figure from search results is treated as bookable and has moved by the time of payment.** Recovery: re-check the live fare or room at the provider before paying, and treat any change as a new decision.
- **Documents, medication or chargers end up in checked baggage or left at home because packing was planned from memory.** Recovery: pack against a written list two days out, with documents and medication in hand luggage, checked off physically.

## Verification checklist

- [ ] Done-evidence exists and is stored outside the thread: a text when check-in opens, details ready to confirm.
- [ ] Every constraint in the request (booking email or details) is visibly respected in the result, not just acknowledged.
- [ ] Every time is stated with its timezone and the connection margin is realistic.
- [ ] Booking references and cancellation terms are saved outside the thread.
- [ ] Nothing was sent, booked, paid, cancelled or shared beyond what was explicitly approved.

## Safety boundaries

- Passport, visa and entry requirements are verified at the official source for the exact nationality and dates; an agent summary is not authority.
- Nothing non-refundable is booked on an unapproved itinerary; cancellation terms are read before payment, not after.
- Live location, hotel room numbers and full itineraries are not shared beyond the people travelling.
- Caddy sees threads that include Caddy, not unrelated conversations; connected-app data is not pulled into group chats.

## Documented capabilities used here

This skill rests on documented Caddy behaviour: reminders, proactive check-ins and approval before sensitive actions in iMessage, RCS or WhatsApp. See [Caddy capabilities](../../capabilities.md) for the full documented set and [Caddy safety and privacy](../../safety-and-privacy.md) for the boundaries summarised above. Vendor claims were reported, not independently tested, when checked on 2026-12-25. NOT VERIFIED for this skill: WhatsApp versus iMessage/RCS availability by region and carrier; whether every named integration is available to every account; and beta behaviour staying stable between runs; and the reliability of this exact workflow end-to-end, which only a low-stakes first run on your own case can establish.
