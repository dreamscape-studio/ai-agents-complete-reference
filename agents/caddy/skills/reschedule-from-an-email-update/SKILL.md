---
name: caddy-reschedule-from-an-email-update
description: Reschedule from an email update with Caddy in iMessage, RCS or WhatsApp, with approval before sensitive actions.
---

# Reschedule from an email update

> Unofficial original material for using Caddy, checked 2026-12-25. Documented capabilities only; anything beyond official pages is marked NOT VERIFIED. See [../../sources.md](../../sources.md).

## Goal

Turn the office moved your appointment by email into the event moved, original notes preserved, change confirmed, without opening another app or inbox.

## Inputs that matter

The update email plus existing event. Missing inputs are the usual cause of a confident wrong answer, so name the source explicitly.

## Approval points

Sending email, creating invites, changing data and placing orders are documented approval points. Keep them that way even after early successes.

## Risk note

Moving the wrong occurrence of a recurring event is the risk to design around: ask for the evidence (time, link, total, draft) in the same reply.

## Refinement loop

After the first run, tell Caddy what was noise and what was missing. Proactive help only stays welcome if its thresholds match your life.

## Worked example

Concrete case: an inbox with 34 unread messages where only two need replies today: a landlord about a leak and a client approving a quote. The request that works here is one complete message, not a drip of corrections:

> "Task: Reschedule from an email update. Details: The update email plus existing event. Missing inputs are the usual cause of a confident wrong answer, so name. Concrete situation: an inbox with 34 unread messages where only two need replies today: a landlord about a leak and a client approving a quote. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Caddy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. The finished artefact you should be holding is: a result you can check against the source in under a minute. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **A draft is sent in the agent's voice rather than yours, or with a commitment you never approved.** Recovery: review every draft before sending, edit the commitment lines yourself, and keep approval per-message for anything binding.
- **An 'important' alert rule is defined by sender alone, so a routine newsletter from the right address crowds out the real signal.** Recovery: define importance by sender plus topic, review a week of alerts, and tighten the rule from what actually mattered.
- **Private detail from a one-to-one thread is summarised into a group thread where it does not belong.** Recovery: keep account, health and money detail in the private thread; group summaries carry only what the group agreed to share.

## Verification checklist

- [ ] Every constraint in the request (The update email plus existing event. Missing inputs are the usual cause of a confident wrong answer, so name) is visibly respected in the result, not just acknowledged.
- [ ] The sent text matches the approved draft exactly, including amounts and dates.
- [ ] Alert rules were reviewed against a real week of messages, not guessed.
- [ ] Nothing was sent, booked, paid, cancelled or shared beyond what was explicitly approved.

## Safety boundaries

- Nothing is sent in your name without your approval of the exact text, until a long clean record earns a narrow, named exception.
- Group threads are treated as public to their members: no addresses, account data or third-party private detail.
- Unexpected messages claiming to be the agent or a contact, asking for codes or payment, are verified through the original thread.
- Caddy sees threads that include Caddy, not unrelated conversations; connected-app data is not pulled into group chats.

## Documented capabilities used here

This skill rests on documented Caddy behaviour: important email alerts and inbox triage with reply drafts. See [Caddy capabilities](../../capabilities.md) for the full documented set and [Caddy safety and privacy](../../safety-and-privacy.md) for the boundaries summarised above. Vendor claims were reported, not independently tested, when checked on 2026-12-25. NOT VERIFIED for this skill: WhatsApp versus iMessage/RCS availability by region and carrier; whether every named integration is available to every account; and beta behaviour staying stable between runs; and the reliability of this exact workflow end-to-end, which only a low-stakes first run on your own case can establish.
