---
name: caddy-group-chat-plan-with-owners-and-dates
description: Group-chat plan with owners and dates with Caddy in iMessage, RCS or WhatsApp, with approval before sensitive actions.
---

# Group-chat plan with owners and dates

> Unofficial original material for using Caddy, checked 2026-12-25. Documented capabilities only; anything beyond official pages is marked NOT VERIFIED. See [../../sources.md](../../sources.md).

## Scenario

Friends planning a trip in a long thread. You text Caddy instead of copying details between apps.

## What good looks like

A reply containing decisions turned into named jobs with dates and reminders, with anything uncertain flagged rather than guessed.

## What to include

The group conversation including caddy, plus who may be contacted and what must never happen without your yes.

## What can go wrong

Account or personal data pulled into a shared thread. The fix is boring and effective: read the confirmation, compare with the source, then approve.

## Next step

If this works twice on low-stakes items, widen the scope one tool or one alert rule at a time; disconnect anything unused.

## Worked example

Concrete case: a group of nine people, three open tasks with no owner, and a fixed date of Saturday 24 January. The request that works here is one complete message, not a drip of corrections:

> "Task: Group-chat plan with owners and dates. Details: The group conversation including caddy, plus who may be contacted and what must never happen without your yes. Concrete situation: a group of nine people, three open tasks with no owner, and a fixed date of Saturday 24 January. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Caddy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. The finished artefact you should be holding is: A reply containing decisions turned into named jobs with dates and reminders, with anything uncertain flagged rather than guessed. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **This skill's own watch-out — account or personal data pulled into a shared thread.** Recovery: pause before acting, go back to the primary source named in this skill, and re-approve the corrected version rather than improvising.
- **A draft is sent in the agent's voice rather than yours, or with a commitment you never approved.** Recovery: review every draft before sending, edit the commitment lines yourself, and keep approval per-message for anything binding.
- **An 'important' alert rule is defined by sender alone, so a routine newsletter from the right address crowds out the real signal.** Recovery: define importance by sender plus topic, review a week of alerts, and tighten the rule from what actually mattered.
- **Private detail from a one-to-one thread is summarised into a group thread where it does not belong.** Recovery: keep account, health and money detail in the private thread; group summaries carry only what the group agreed to share.

## Verification checklist

- [ ] Done-evidence exists and is stored outside the thread: A reply containing decisions turned into named jobs with dates and reminders, with anything uncertain flagged rather than guessed.
- [ ] Every constraint in the request (The group conversation including caddy, plus who may be contacted and what must never happen without your yes) is visibly respected in the result, not just acknowledged.
- [ ] The sent text matches the approved draft exactly, including amounts and dates.
- [ ] Alert rules were reviewed against a real week of messages, not guessed.
- [ ] Nothing was sent, booked, paid, cancelled or shared beyond what was explicitly approved.

## Safety boundaries

- Nothing is sent in your name without your approval of the exact text, until a long clean record earns a narrow, named exception.
- Group threads are treated as public to their members: no addresses, account data or third-party private detail.
- Unexpected messages claiming to be the agent or a contact, asking for codes or payment, are verified through the original thread.
- Caddy sees threads that include Caddy, not unrelated conversations; connected-app data is not pulled into group chats.

## Documented capabilities used here

This skill rests on documented Caddy behaviour: lightweight research inside group chats, visible to the group. See [Caddy capabilities](../../capabilities.md) for the full documented set and [Caddy safety and privacy](../../safety-and-privacy.md) for the boundaries summarised above. Vendor claims were reported, not independently tested, when checked on 2026-12-25. NOT VERIFIED for this skill: WhatsApp versus iMessage/RCS availability by region and carrier; whether every named integration is available to every account; and beta behaviour staying stable between runs; and the reliability of this exact workflow end-to-end, which only a low-stakes first run on your own case can establish.
