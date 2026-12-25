---
name: caddy-home-insurance-renewal-watch
description: Home insurance renewal email watch with Caddy. Use when the renewal email must not drown in the inbox
---

# Caddy - Home insurance renewal email watch

[Category index](../README.md) | [Caddy overview](../../README.md) | [Capabilities](../../capabilities.md) | [Sources](../../sources.md)

> Original community material for Caddy, checked 2026-12-25. Unofficial; not affiliated with Caddy Technologies Inc. Vendor claims are reported, not independently tested. NOT VERIFIED means unconfirmed from official/public sources on the check date.

## When to use
Reach for this skill in the situation it was written for: the renewal email must not drown in the inbox. It is built only on documented Caddy behaviour: proactive check-ins about changes, deadlines, conflicts and opportunities in connected tools, important-email alerts with suggested next actions, one-off and recurring reminders, morning brief and end-of-day wrap-up, calendar work and meeting scheduling, inbox triage and reply drafts, document finding, receipt and expense logging from screenshots, meeting notes into action items, website tasks such as carts, bookings and check-in with review before orders, group-chat coordination, and Siri dictation to text Caddy.

## Inputs
insurer sender, renewal date, premium change threshold, documents. Give these up front, in one message where the channel allows it; corrections drip-fed afterwards are the main source of wrong or generic replies.

## Steps
1. Start from the outcome, not the tool: watch for the renewal email and alert with the change summary. Note the date by which it must be true.
2. Prepare the inputs (insurer sender, renewal date, premium change threshold, documents) in one place so the request is a single complete message, not a drip of corrections.
3. Ask for the outcome in the shape you will act on: watch for the renewal email and alert with the change summary.
4. Check the reply against the primary source for anything involving money, dates, or another person.
5. Act, then report what you chose; unreported decisions are how remembered context goes stale.
6. File the evidence (renewal documents filed with decision) and note one thing to phrase better next time.

## Practice drill
Run this once on a low-stakes case this week: watch for the renewal email and alert with the change summary. Score it on three things only: was the next step clear, was it on time, and did you act on it. Repeat with one phrasing change and compare; skill here is mostly input quality.

## Approval gate
Approval before sensitive actions is documented: sending email, creating invites, changing data and placing orders wait for your explicit yes, and in group chats Caddy sees only that thread, not connected-app data. For this skill specifically, nothing irreversible happens on the strength of a reply alone: check the proposal, then say yes, no, or what to change.

## Evidence of completion
Renewal documents filed with decision. Keep it outside the conversation (your files, calendar, or bank record) so it survives a lost thread, a new phone, or leaving the service.

## Limits and NOT VERIFIED
- coverage decisions need the full policy, not a summary
- Paid tier names and prices, numerical usage limits, regional and carrier availability, WhatsApp availability by country, current beta status, and whether every named integration is available to every account are NOT VERIFIED.
- Pricing and availability are a dated snapshot (2026-12-25): the official summary page states free to use, terms say certain features may require payment with pricing provided in the service and access may be trial, beta or evaluation basis; no official price list was confirmed. Confirm current terms on the official site before paying or relying on a limit.
- See [safety and privacy](../../safety-and-privacy.md) and [pricing and limits](../../pricing-and-limits.md) before sharing sensitive material or committing money.

## Worked example

Concrete case: a renewal quote of $412 against last year's $338, renewal date 9 January, walk-away point $360. The request that works here is one complete message, not a drip of corrections:

> "Task: Handle the situation where the renewal email must not drown in the inbox. Details: insurer sender, renewal date, premium change threshold, documents. Concrete situation: a renewal quote of $412 against last year's $338, renewal date 9 January, walk-away point $360. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Caddy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. It follows the skill's own sequence — in particular: prepare the inputs (insurer sender, renewal date, premium change threshold, documents) in one place so the request is a single complete message, not a drip of…. The finished artefact you should be holding is: Renewal documents filed with decision. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **The baseline is recorded from memory instead of the document, so the 'saving' is measured against a price nobody was actually paying.** Recovery: re-read the invoice or statement line, record amount and date exactly as shown, and restart the comparison from that figure.
- **A promised credit or lower rate never lands on the next bill, yet the errand was already closed as a win.** Recovery: reopen it on the follow-up date, compare the new invoice line by line, and chase the promise with the confirmation reference.
- **Gross savings are quoted while plan, credit or fee costs for the same period are left out.** Recovery: net every cost of the period against the saving and report claimed, promised and realised amounts separately.

## Verification checklist

- [ ] Done-evidence exists and is stored outside the thread: Renewal documents filed with decision.
- [ ] Every constraint in the request (insurer sender, renewal date, premium change threshold, documents) is visibly respected in the result, not just acknowledged.
- [ ] The baseline amount and date match the source document, not a recollection.
- [ ] Claimed, promised and realised amounts are reported as three separate numbers.
- [ ] Nothing was sent, booked, paid, cancelled or shared beyond what was explicitly approved.

## Safety boundaries

- No payment, cancellation or plan change goes through on silence or an old approval; the exact action and total are shown first.
- Full card numbers, one-time codes and account passwords never enter the thread, even if a merchant page asks for them.
- A saving is only real when it appears as a bank credit, a lower invoice or an avoided charge — never on a summary's say-so.
- Caddy sees threads that include Caddy, not unrelated conversations; connected-app data is not pulled into group chats.

## Documented capabilities used here

This skill rests on documented Caddy behaviour: important email alerts and inbox triage with reply drafts. See [Caddy capabilities](../../capabilities.md) for the full documented set and [Caddy safety and privacy](../../safety-and-privacy.md) for the boundaries summarised above. Vendor claims were reported, not independently tested, when checked on 2026-12-25. NOT VERIFIED for this skill: WhatsApp versus iMessage/RCS availability by region and carrier; whether every named integration is available to every account; and beta behaviour staying stable between runs; and the reliability of this exact workflow end-to-end, which only a low-stakes first run on your own case can establish.

## Related pages
- [Caddy overview](../../README.md)
- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [Pricing and limits](../../pricing-and-limits.md)
- [Sources](../../sources.md)
- [Category index](../README.md)
