---
name: caddy-roommate-chore-and-bill-rotation
description: Roommate chore and bill rotation with Caddy in iMessage, RCS or WhatsApp, with approval before sensitive actions.
---

# Roommate chore and bill rotation

> Unofficial original material for using Caddy, checked 2026-12-25. Documented capabilities only; anything beyond official pages is marked NOT VERIFIED. See [../../sources.md](../../sources.md).

## Scenario

Shared flat, recurring friction. You text Caddy instead of copying details between apps.

## What good looks like

A reply containing reminders to the right person each cycle, with anything uncertain flagged rather than guessed.

## What to include

Rotation rules agreed in-thread, plus who may be contacted and what must never happen without your yes.

## What can go wrong

Reminding the wrong person after a swap. The fix is boring and effective: read the confirmation, compare with the source, then approve.

## Next step

If this works twice on low-stakes items, widen the scope one tool or one alert rule at a time; disconnect anything unused.

## Worked example

Concrete case: a renewal quote of $412 against last year's $338, renewal date 9 January, walk-away point $360. The request that works here is one complete message, not a drip of corrections:

> "Task: Roommate chore and bill rotation. Details: Rotation rules agreed in-thread, plus who may be contacted and what must never happen without your yes. Concrete situation: a renewal quote of $412 against last year's $338, renewal date 9 January, walk-away point $360. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Caddy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. The finished artefact you should be holding is: A reply containing reminders to the right person each cycle, with anything uncertain flagged rather than guessed. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **This skill's own watch-out — reminding the wrong person after a swap.** Recovery: pause before acting, go back to the primary source named in this skill, and re-approve the corrected version rather than improvising.
- **The baseline is recorded from memory instead of the document, so the 'saving' is measured against a price nobody was actually paying.** Recovery: re-read the invoice or statement line, record amount and date exactly as shown, and restart the comparison from that figure.
- **A promised credit or lower rate never lands on the next bill, yet the errand was already closed as a win.** Recovery: reopen it on the follow-up date, compare the new invoice line by line, and chase the promise with the confirmation reference.
- **Gross savings are quoted while plan, credit or fee costs for the same period are left out.** Recovery: net every cost of the period against the saving and report claimed, promised and realised amounts separately.

## Verification checklist

- [ ] Done-evidence exists and is stored outside the thread: A reply containing reminders to the right person each cycle, with anything uncertain flagged rather than guessed.
- [ ] Every constraint in the request (Rotation rules agreed in-thread, plus who may be contacted and what must never happen without your yes) is visibly respected in the result, not just acknowledged.
- [ ] The baseline amount and date match the source document, not a recollection.
- [ ] Claimed, promised and realised amounts are reported as three separate numbers.
- [ ] Nothing was sent, booked, paid, cancelled or shared beyond what was explicitly approved.

## Safety boundaries

- No payment, cancellation or plan change goes through on silence or an old approval; the exact action and total are shown first.
- Full card numbers, one-time codes and account passwords never enter the thread, even if a merchant page asks for them.
- A saving is only real when it appears as a bank credit, a lower invoice or an avoided charge — never on a summary's say-so.
- Caddy sees threads that include Caddy, not unrelated conversations; connected-app data is not pulled into group chats.

## Documented capabilities used here

This skill rests on documented Caddy behaviour: reminders, proactive check-ins and approval before sensitive actions in iMessage, RCS or WhatsApp. See [Caddy capabilities](../../capabilities.md) for the full documented set and [Caddy safety and privacy](../../safety-and-privacy.md) for the boundaries summarised above. Vendor claims were reported, not independently tested, when checked on 2026-12-25. NOT VERIFIED for this skill: WhatsApp versus iMessage/RCS availability by region and carrier; whether every named integration is available to every account; and beta behaviour staying stable between runs; and the reliability of this exact workflow end-to-end, which only a low-stakes first run on your own case can establish.
