---
name: caddy-meal-plan-into-shopping-list
description: Meal plan into shopping list with Caddy in iMessage, RCS or WhatsApp, with approval before sensitive actions.
---

# Meal plan into shopping list

> Unofficial original material for using Caddy, checked 2026-12-25. Documented capabilities only; anything beyond official pages is marked NOT VERIFIED. See [../../sources.md](../../sources.md).

## When this helps

Use this when weekly plan agreed in chat. The win is not speed alone; it is that the detail stops living only in a thread you must remember to re-read.

## What to give Caddy

Provide the plan and household staples. One text with the outcome, the window and the constraint beats five fragments sent over an hour.

## Expected result

Caddy should return a deduplicated list grouped for the store. Check names, dates, timezones and totals before you approve anything that sends, invites or spends.

## Watch out

The main failure mode is allergies or dietary needs dropped from the list. If the reply is ambiguous, ask Caddy to restate what it will do before it does it.

## Try this text

"Handle meal plan into shopping list: use the plan and household staples; show me a deduplicated list grouped for the store before any sending, inviting or ordering."

## Worked example

Concrete case: a fridge with chicken thighs, spinach, half a lemon and rice, dinner for four in 35 minutes, one child refuses spicy food. The request that works here is one complete message, not a drip of corrections:

> "Task: Meal plan into shopping list. Details: the plan and household staples. Concrete situation: a fridge with chicken thighs, spinach, half a lemon and rice, dinner for four in 35 minutes, one child refuses spicy food. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Caddy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. The finished artefact you should be holding is: a deduplicated list grouped for the store. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **This skill's own watch-out — allergies or dietary needs dropped from the list.** Recovery: pause before acting, go back to the primary source named in this skill, and re-approve the corrected version rather than improvising.
- **The cheapest headline price wins while delivery, duties or a restocking fee quietly make it the dearest option.** Recovery: compare delivered totals only, with every fee itemised, and reject any listing that hides a fee until checkout.
- **A near-identical variant (size, colour, capacity, model year) is substituted because the exact one is out of stock.** Recovery: stop at the approval gate, show the substitution explicitly, and only proceed on a fresh yes.
- **The item arrives wrong or damaged and the return window is discovered after it has closed.** Recovery: photograph the parcel and item on arrival, log the return deadline the same day, and file the claim inside the window.

## Verification checklist

- [ ] Done-evidence exists and is stored outside the thread: a deduplicated list grouped for the store.
- [ ] Every constraint in the request (the plan and household staples) is visibly respected in the result, not just acknowledged.
- [ ] The delivered total, variant and arrival date on the confirmation match what was approved.
- [ ] The return or claim deadline is written down with the order reference.
- [ ] Nothing was sent, booked, paid, cancelled or shared beyond what was explicitly approved.

## Safety boundaries

- Checkout happens only after approval of the exact basket and delivered total; a changed total means a new approval.
- Marketplace sellers are screened before payment: no off-platform payment, no gift-card payment, no pressure deadline.
- Order confirmations, tracking links and return labels are kept outside the thread so a lost chat cannot strand a refund.
- Caddy sees threads that include Caddy, not unrelated conversations; connected-app data is not pulled into group chats.

## Documented capabilities used here

This skill rests on documented Caddy behaviour: shopping carts, bookings and check-in under a spend ceiling you set. See [Caddy capabilities](../../capabilities.md) for the full documented set and [Caddy safety and privacy](../../safety-and-privacy.md) for the boundaries summarised above. Vendor claims were reported, not independently tested, when checked on 2026-12-25. NOT VERIFIED for this skill: WhatsApp versus iMessage/RCS availability by region and carrier; whether every named integration is available to every account; and beta behaviour staying stable between runs; and the reliability of this exact workflow end-to-end, which only a low-stakes first run on your own case can establish.
