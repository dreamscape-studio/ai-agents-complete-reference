---
name: caddy-shopping-cart-from-a-dinner-plan
description: Shopping cart from a dinner plan with Caddy in iMessage, RCS or WhatsApp, with approval before sensitive actions.
---

# Shopping cart from a dinner plan

> Unofficial original material for using Caddy, checked 2026-12-25. Documented capabilities only; anything beyond official pages is marked NOT VERIFIED. See [../../sources.md](../../sources.md).

## Goal

Turn a recipe or plan lists ingredients into a filled cart under a budget, total shown before ordering, without opening another app or inbox.

## Inputs that matter

The plan and your usual store. Missing inputs are the usual cause of a confident wrong answer, so name the source explicitly.

## Approval points

Sending email, creating invites, changing data and placing orders are documented approval points. Keep them that way even after early successes.

## Risk note

Substitutions or quantities you would never buy is the risk to design around: ask for the evidence (time, link, total, draft) in the same reply.

## Refinement loop

After the first run, tell Caddy what was noise and what was missing. Proactive help only stays welcome if its thresholds match your life.

## Worked example

Concrete case: a fridge with chicken thighs, spinach, half a lemon and rice, dinner for four in 35 minutes, one child refuses spicy food. The request that works here is one complete message, not a drip of corrections:

> "Task: Shopping cart from a dinner plan. Details: The plan and your usual store. Missing inputs are the usual cause of a confident wrong answer, so name the. Concrete situation: a fridge with chicken thighs, spinach, half a lemon and rice, dinner for four in 35 minutes, one child refuses spicy food. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Caddy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. The finished artefact you should be holding is: a result you can check against the source in under a minute. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **The cheapest headline price wins while delivery, duties or a restocking fee quietly make it the dearest option.** Recovery: compare delivered totals only, with every fee itemised, and reject any listing that hides a fee until checkout.
- **A near-identical variant (size, colour, capacity, model year) is substituted because the exact one is out of stock.** Recovery: stop at the approval gate, show the substitution explicitly, and only proceed on a fresh yes.
- **The item arrives wrong or damaged and the return window is discovered after it has closed.** Recovery: photograph the parcel and item on arrival, log the return deadline the same day, and file the claim inside the window.

## Verification checklist

- [ ] Every constraint in the request (The plan and your usual store. Missing inputs are the usual cause of a confident wrong answer, so name the) is visibly respected in the result, not just acknowledged.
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
