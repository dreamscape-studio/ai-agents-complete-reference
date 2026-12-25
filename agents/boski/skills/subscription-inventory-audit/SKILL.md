---
name: boski-subscription-inventory-audit
description: Build a complete list of recurring charges from email receipts and statements the user supplies, separating active, trial, paused and already-cancelled plans
---

# Subscription inventory audit (Boski skill)

[Boski overview](../../README.md) | [Skills index](../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Boski. Documented capabilities are vendor claims, not independently tested performance; anything unconfirmed is marked NOT VERIFIED. Official sources win on conflict.

## When to use this skill

Use it when the errand is to build a complete list of recurring charges from email receipts and statements the user supplies, separating active, trial, paused and already-cancelled plans. Boski is a messaging-first consumer agent documented for money-saving errands and shopping; this skill is an original workflow for delegating that errand well, whether the agent executes it in its browser or prepares it for you. Capability details beyond the documented set are NOT VERIFIED.

## Inputs to collect before delegating

- The source document: invoice, receipt photo, statement line, order confirmation or listing link.
- Your ceiling: maximum spend, minimum acceptable saving, or walk-away point.
- Your deadline and what happens if it is missed.
- What must never happen without your explicit approval.

## Procedure

1. State the errand in one sentence: build a complete list of recurring charges from email receipts and statements the user supplies, separating active, trial, paused and already-cancelled plans.
2. Collect the source documents first (invoice, receipt, statement extract or listing links) and record dates and amounts exactly as shown; mark anything unreadable instead of guessing.
3. Record the baseline before acting: the price, charge or term that would apply if nobody intervened, with its source and date.
4. Prepare the action but stop at the approval gate: show the exact cancellation, message, claim or checkout, with totals, and wait for an explicit yes.
5. Execute only the approved version. If the merchant or site changes terms mid-flow, stop and re-approve rather than improvising.
6. Capture evidence of done: a table with merchant, amount, cadence, next renewal and source document for every row.
7. Enter the outcome in the savings ledger as claimed, promised or realised; only money seen in a bank credit, a lower invoice or an avoided charge counts as realised.
8. Set the follow-up check date (next billing date, promised credit month or refund deadline) before closing the errand.

## Approval gate

Nothing that spends money, cancels a service, or sends a message in your name proceeds on silence or on an old approval. The approval request must show the exact action and total so you can verify it in under a minute.

## Evidence of done

A table with merchant, amount, cadence, next renewal and source document for every row. A summary saying "done" without that evidence is a claim, not a result.

## Failure mode to watch

Treating a one-off purchase with a similar merchant name as a subscription. If this appears, pause the errand, preserve the evidence gathered so far, and decide again with the corrected facts.

## Savings verification

Report three numbers separately: claimed saving, promised saving and realised saving. Annualise only charges that would genuinely have repeated, and net the agent plan and credit cost for the period before calling the errand profitable.

## Worked example

Concrete case: three recurring charges of $12.99, $19.99 and $6.49 in one statement month, only one still wanted, next renewal 17 December. The request that works here is one complete message, not a drip of corrections:

> "Task: Build a complete list of recurring charges from email receipts and statements the user supplies, separating active, trial, paused and already-cancelled plans. Details: The source document: invoice, receipt photo, statement line, order confirmation or listing link; Your ceiling: maximum spend, minimum acceptable saving, or walk-away point; Your deadline and what happens if it is missed. Concrete situation: three recurring charges of $12.99, $19.99 and $6.49 in one statement month, only one still wanted, next renewal 17 December. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Boski restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. It follows the skill's own sequence — in particular: state the errand in one sentence: build a complete list of recurring charges from email receipts and statements the user supplies, separating active, trial,…. The finished artefact you should be holding is: A table with merchant, amount, cadence, next renewal and source document for every row. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **This skill's own watch-out — treating a one-off purchase with a similar merchant name as a subscription.** Recovery: pause before acting, go back to the primary source named in this skill, and re-approve the corrected version rather than improvising.
- **The baseline is recorded from memory instead of the document, so the 'saving' is measured against a price nobody was actually paying.** Recovery: re-read the invoice or statement line, record amount and date exactly as shown, and restart the comparison from that figure.
- **A promised credit or lower rate never lands on the next bill, yet the errand was already closed as a win.** Recovery: reopen it on the follow-up date, compare the new invoice line by line, and chase the promise with the confirmation reference.
- **Gross savings are quoted while plan, credit or fee costs for the same period are left out.** Recovery: net every cost of the period against the saving and report claimed, promised and realised amounts separately.

## Verification checklist

- [ ] Done-evidence exists and is stored outside the thread: A table with merchant, amount, cadence, next renewal and source document for every row.
- [ ] Every constraint in the request (The source document: invoice, receipt photo, statement line, order confirmation or listing link; Your ceiling: maximum spend, minimum acceptable saving, or walk-away point; Your deadline and what happens if it is missed) is visibly respected in the result, not just acknowledged.
- [ ] The baseline amount and date match the source document, not a recollection.
- [ ] Claimed, promised and realised amounts are reported as three separate numbers.
- [ ] Nothing was sent, booked, paid, cancelled or shared beyond what was explicitly approved.

## Safety boundaries

- No payment, cancellation or plan change goes through on silence or an old approval; the exact action and total are shown first.
- Full card numbers, one-time codes and account passwords never enter the thread, even if a merchant page asks for them.
- A saving is only real when it appears as a bank credit, a lower invoice or an avoided charge — never on a summary's say-so.
- Full value requires trusting Boski with saved logins, email/calendar and payment methods; grant that access in stages, not at signup.

## Documented capabilities used here

This skill rests on documented Boski behaviour: finding forgotten subscriptions from email/statements and cancelling selected ones. See [Boski capabilities](../../capabilities.md) for the full documented set and [Boski safety and privacy](../../safety-and-privacy.md) for the boundaries summarised above. Vendor claims were reported, not independently tested, when checked on 2026-12-25. NOT VERIFIED for this skill: reliability beyond vendor claims from a very new product (major pivot/relaunch October 2026); the weekly usage allowance; and whether a given retailer or cancellation route will cooperate; and the reliability of this exact workflow end-to-end, which only a low-stakes first run on your own case can establish.
