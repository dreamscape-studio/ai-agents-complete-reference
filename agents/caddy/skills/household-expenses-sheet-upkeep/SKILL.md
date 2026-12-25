---
name: caddy-household-expenses-sheet-upkeep
description: Household expenses sheet upkeep with Caddy in iMessage, RCS or WhatsApp, with approval before sensitive actions.
---

# Household expenses sheet upkeep

> Unofficial original material for using Caddy, checked 2026-12-25. Documented capabilities only; anything beyond official pages is marked NOT VERIFIED. See [../../sources.md](../../sources.md).

## The problem

Shared spending tracked in a sheet is exactly the scattered-information problem Caddy is documented to address: calendars and conversations turned into actionable items.

## Setup

Start in your private Caddy thread unless everyone affected is in the group. Have receipts plus category rules ready; connect a tool only if the task truly needs its data.

## Workflow

1. State the outcome in one sentence.
2. Add constraints and the approval gate.
3. Review entries added with links beside each row.
4. Approve, edit, or stop — silence is not approval.

## Failure mode

Guard against personal purchases mixed into a shared sheet. Beta behaviour varies; verify the first few runs against the source.

## Done when

You can point to entries added with links beside each row and confirm it matches the source material.

## Worked example

Concrete case: a receipt photo for $23.40 of printer paper, merchant and date legible, to land in the expenses sheet before month-end. The request that works here is one complete message, not a drip of corrections:

> "Task: Household expenses sheet upkeep. Details: Start in your private Caddy thread unless everyone affected is in the group. Have receipts plus category; connect a tool only if the task truly needs its data. Concrete situation: a receipt photo for $23.40 of printer paper, merchant and date legible, to land in the expenses sheet before month-end. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Caddy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. It follows the skill's own sequence — in particular: review entries added with links beside each row. The finished artefact you should be holding is: You can point to entries added with links beside each row and confirm it matches the source material. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **This skill's own watch-out — guard against personal purchases mixed into a shared sheet. Beta behaviour varies; verify the first few runs against the source.** Recovery: pause before acting, go back to the primary source named in this skill, and re-approve the corrected version rather than improvising.
- **The baseline is recorded from memory instead of the document, so the 'saving' is measured against a price nobody was actually paying.** Recovery: re-read the invoice or statement line, record amount and date exactly as shown, and restart the comparison from that figure.
- **A promised credit or lower rate never lands on the next bill, yet the errand was already closed as a win.** Recovery: reopen it on the follow-up date, compare the new invoice line by line, and chase the promise with the confirmation reference.
- **Gross savings are quoted while plan, credit or fee costs for the same period are left out.** Recovery: net every cost of the period against the saving and report claimed, promised and realised amounts separately.

## Verification checklist

- [ ] Done-evidence exists and is stored outside the thread: You can point to entries added with links beside each row and confirm it matches the source material.
- [ ] Every constraint in the request (Start in your private Caddy thread unless everyone affected is in the group. Have receipts plus category; connect a tool only if the task truly needs its data) is visibly respected in the result, not just acknowledged.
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
