---
name: caddy-vet-vaccination-records
description: Vet appointment and vaccination records with Caddy. Use when pet vaccination boosters lapse because records live in email
---

# Caddy - Vet appointment and vaccination records

[Category index](../README.md) | [Caddy overview](../../README.md) | [Capabilities](../../capabilities.md) | [Sources](../../sources.md)

> Original community material for Caddy, checked 2026-12-25. Unofficial; not affiliated with Caddy Technologies Inc. Vendor claims are reported, not independently tested. NOT VERIFIED means unconfirmed from official/public sources on the check date.

## When to use
Use this skill when pet vaccination boosters lapse because records live in email. It is built only on documented Caddy behaviour: proactive check-ins about changes, deadlines, conflicts and opportunities in connected tools, important-email alerts with suggested next actions, one-off and recurring reminders, morning brief and end-of-day wrap-up, calendar work and meeting scheduling, inbox triage and reply drafts, document finding, receipt and expense logging from screenshots, meeting notes into action items, website tasks such as carts, bookings and check-in with review before orders, group-chat coordination, and Siri dictation to text Caddy.

## Inputs
pet details, last vaccination dates, vet contact, boarding requirements. Give these up front, in one message where the channel allows it; corrections drip-fed afterwards are the main source of wrong or generic replies.

## Steps
1. Start from the outcome, not the tool: track booster dates and book around boarding deadlines. Note the date by which it must be true.
2. Prepare the inputs (pet details, last vaccination dates, vet contact, boarding requirements) in one place so the request is a single complete message, not a drip of corrections.
3. Ask for the outcome in the shape you will act on: track booster dates and book around boarding deadlines.
4. Check the reply against the primary source for anything involving money, dates, or another person.
5. Act, then report what you chose; unreported decisions are how remembered context goes stale.
6. File the evidence (vaccination records filed) and note one thing to phrase better next time.

## Practice drill
Run this once on a low-stakes case this week: track booster dates and book around boarding deadlines. Score it on three things only: was the next step clear, was it on time, and did you act on it. Repeat with one phrasing change and compare; skill here is mostly input quality.

## Approval gate
Approval before sensitive actions is documented: sending email, creating invites, changing data and placing orders wait for your explicit yes, and in group chats Caddy sees only that thread, not connected-app data. For this skill specifically, nothing irreversible happens on the strength of a reply alone: check the proposal, then say yes, no, or what to change.

## Evidence of completion
Vaccination records filed. Keep it outside the conversation (your files, calendar, or bank record) so it survives a lost thread, a new phone, or leaving the service.

## Limits and NOT VERIFIED
- boarding kennels need records; keep your own copies
- Paid tier names and prices, numerical usage limits, regional and carrier availability, WhatsApp availability by country, current beta status, and whether every named integration is available to every account are NOT VERIFIED.
- Pricing and availability are a dated snapshot (2026-12-25): the official summary page states free to use, terms say certain features may require payment with pricing provided in the service and access may be trial, beta or evaluation basis; no official price list was confirmed. Confirm current terms on the official site before paying or relying on a limit.
- See [safety and privacy](../../safety-and-privacy.md) and [pricing and limits](../../pricing-and-limits.md) before sharing sensitive material or committing money.

## Worked example

Concrete case: a vaccination booster due the week of 12 January, pet passport and last vaccination record to take along. The request that works here is one complete message, not a drip of corrections:

> "Task: Handle the situation where pet vaccination boosters lapse because records live in email. Details: pet details, last vaccination dates, vet contact, boarding requirements. Concrete situation: a vaccination booster due the week of 12 January, pet passport and last vaccination record to take along. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Caddy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. It follows the skill's own sequence — in particular: prepare the inputs (pet details, last vaccination dates, vet contact, boarding requirements) in one place so the request is a single complete message, not a…. The finished artefact you should be holding is: Vaccination records filed. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **Prep instructions (fasting, stopping a supplement, bringing a form) are invented or half-remembered instead of sourced.** Recovery: take prep rules only from the provider's own message or leaflet, and confirm anything ambiguous with the clinic or pharmacy directly.
- **A reminder fires at the appointment time rather than early enough to act on, so the prep window is already missed.** Recovery: set the reminder at the last moment the prep can still start, with the prep itself in the reminder text.
- **Symptoms or results are interpreted by the agent as if it were a clinician.** Recovery: treat output as logistics only; diagnosis, dosage changes and worrying symptoms go to a qualified professional or emergency service.

## Verification checklist

- [ ] Done-evidence exists and is stored outside the thread: Vaccination records filed.
- [ ] Every constraint in the request (pet details, last vaccination dates, vet contact, boarding requirements) is visibly respected in the result, not just acknowledged.
- [ ] Prep instructions match the provider's own wording, including times.
- [ ] The reminder fires early enough to complete the prep, tested once before it matters.
- [ ] Nothing was sent, booked, paid, cancelled or shared beyond what was explicitly approved.

## Safety boundaries

- This is scheduling and reminders, not medical advice: no diagnosis, no dosage decisions, no interpretation of results.
- Health details are shared on a need-to-know basis only, and never in a group thread.
- Medication names and doses are copied from the label or prescription, never reconstructed from memory.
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
