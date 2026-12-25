---
name: caddy-email-appointment-into-calendar-event
description: Email appointment into calendar event with Caddy in iMessage, RCS or WhatsApp, with approval before sensitive actions.
---

# Email appointment into calendar event

> Unofficial original material for using Caddy, checked 2026-12-25. Documented capabilities only; anything beyond official pages is marked NOT VERIFIED. See [../../sources.md](../../sources.md).

## The problem

A dentist or school email holds the real date is exactly the scattered-information problem Caddy is documented to address: calendars and conversations turned into actionable items.

## Setup

Start in your private Caddy thread unless everyone affected is in the group. Have the email thread ready; connect a tool only if the task truly needs its data.

## Workflow

1. State the outcome in one sentence.
2. Add constraints and the approval gate.
3. Review an event with time, place and notes, listed back for checking.
4. Approve, edit, or stop — silence is not approval.

## Failure mode

Guard against timezone or AM/PM misread in the source email. Beta behaviour varies; verify the first few runs against the source.

## Done when

You can point to an event with time, place and notes, listed back for checking and confirm it matches the source material.

## Worked example

Concrete case: an inbox with 34 unread messages where only two need replies today: a landlord about a leak and a client approving a quote. The request that works here is one complete message, not a drip of corrections:

> "Task: Email appointment into calendar event. Details: Start in your private Caddy thread unless everyone affected is in the group. Have the email thread ready; connect a tool only if the task truly needs its data. Concrete situation: an inbox with 34 unread messages where only two need replies today: a landlord about a leak and a client approving a quote. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Caddy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. It follows the skill's own sequence — in particular: review an event with time, place and notes, listed back for checking. The finished artefact you should be holding is: You can point to an event with time, place and notes, listed back for checking and confirm it matches the source material. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **This skill's own watch-out — guard against timezone or AM/PM misread in the source email. Beta behaviour varies; verify the first few runs against the source.** Recovery: pause before acting, go back to the primary source named in this skill, and re-approve the corrected version rather than improvising.
- **A draft is sent in the agent's voice rather than yours, or with a commitment you never approved.** Recovery: review every draft before sending, edit the commitment lines yourself, and keep approval per-message for anything binding.
- **An 'important' alert rule is defined by sender alone, so a routine newsletter from the right address crowds out the real signal.** Recovery: define importance by sender plus topic, review a week of alerts, and tighten the rule from what actually mattered.
- **Private detail from a one-to-one thread is summarised into a group thread where it does not belong.** Recovery: keep account, health and money detail in the private thread; group summaries carry only what the group agreed to share.

## Verification checklist

- [ ] Done-evidence exists and is stored outside the thread: You can point to an event with time, place and notes, listed back for checking and confirm it matches the source material.
- [ ] Every constraint in the request (Start in your private Caddy thread unless everyone affected is in the group. Have the email thread ready; connect a tool only if the task truly needs its data) is visibly respected in the result, not just acknowledged.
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
