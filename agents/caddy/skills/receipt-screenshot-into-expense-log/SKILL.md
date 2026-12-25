---
name: caddy-receipt-screenshot-into-expense-log
description: Receipt screenshot into expense log with Caddy in iMessage, RCS or WhatsApp, with approval before sensitive actions.
---

# Receipt screenshot into expense log

> Unofficial original material for using Caddy, checked 2026-12-25. Documented capabilities only; anything beyond official pages is marked NOT VERIFIED. See [../../sources.md](../../sources.md).

## Goal

Turn paper and screenshot receipts piling up into amount, merchant, date and category logged, photo filed, link returned, without opening another app or inbox.

## Inputs that matter

Clear receipt photos. Missing inputs are the usual cause of a confident wrong answer, so name the source explicitly.

## Approval points

Sending email, creating invites, changing data and placing orders are documented approval points. Keep them that way even after early successes.

## Risk note

Misread totals or duplicate logging of the same receipt is the risk to design around: ask for the evidence (time, link, total, draft) in the same reply.

## Refinement loop

After the first run, tell Caddy what was noise and what was missing. Proactive help only stays welcome if its thresholds match your life.

## Worked example

Concrete case: a receipt photo for $23.40 of printer paper, merchant and date legible, to land in the expenses sheet before month-end. The request that works here is one complete message, not a drip of corrections:

> "Task: Receipt screenshot into expense log. Details: Clear receipt photos. Missing inputs are the usual cause of a confident wrong answer, so name the source. Concrete situation: a receipt photo for $23.40 of printer paper, merchant and date legible, to land in the expenses sheet before month-end. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Caddy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. The finished artefact you should be holding is: a result you can check against the source in under a minute. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **The baseline is recorded from memory instead of the document, so the 'saving' is measured against a price nobody was actually paying.** Recovery: re-read the invoice or statement line, record amount and date exactly as shown, and restart the comparison from that figure.
- **A promised credit or lower rate never lands on the next bill, yet the errand was already closed as a win.** Recovery: reopen it on the follow-up date, compare the new invoice line by line, and chase the promise with the confirmation reference.
- **Gross savings are quoted while plan, credit or fee costs for the same period are left out.** Recovery: net every cost of the period against the saving and report claimed, promised and realised amounts separately.

## Verification checklist

- [ ] Every constraint in the request (Clear receipt photos. Missing inputs are the usual cause of a confident wrong answer, so name the source) is visibly respected in the result, not just acknowledged.
- [ ] The baseline amount and date match the source document, not a recollection.
- [ ] Claimed, promised and realised amounts are reported as three separate numbers.
- [ ] Nothing was sent, booked, paid, cancelled or shared beyond what was explicitly approved.

## Safety boundaries

- No payment, cancellation or plan change goes through on silence or an old approval; the exact action and total are shown first.
- Full card numbers, one-time codes and account passwords never enter the thread, even if a merchant page asks for them.
- A saving is only real when it appears as a bank credit, a lower invoice or an avoided charge — never on a summary's say-so.
- Caddy sees threads that include Caddy, not unrelated conversations; connected-app data is not pulled into group chats.

## Documented capabilities used here

This skill rests on documented Caddy behaviour: expenses captured from screenshots, with amount, merchant and date returned. See [Caddy capabilities](../../capabilities.md) for the full documented set and [Caddy safety and privacy](../../safety-and-privacy.md) for the boundaries summarised above. Vendor claims were reported, not independently tested, when checked on 2026-12-25. NOT VERIFIED for this skill: WhatsApp versus iMessage/RCS availability by region and carrier; whether every named integration is available to every account; and beta behaviour staying stable between runs; and the reliability of this exact workflow end-to-end, which only a low-stakes first run on your own case can establish.
