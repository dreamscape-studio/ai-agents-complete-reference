---
name: caddy-client-meeting-prep-brief
description: Client meeting prep brief with Caddy in iMessage, RCS or WhatsApp, with approval before sensitive actions.
---

# Client meeting prep brief

> Unofficial original material for using Caddy, checked 2026-12-25. Documented capabilities only; anything beyond official pages is marked NOT VERIFIED. See [../../sources.md](../../sources.md).

## Scenario

Call in an hour, context in email and docs. You text Caddy instead of copying details between apps.

## What good looks like

A reply containing a short brief: last thread, open items, documents, with anything uncertain flagged rather than guessed.

## What to include

Client name and meeting time, plus who may be contacted and what must never happen without your yes.

## What can go wrong

Mixing two clients with similar names. The fix is boring and effective: read the confirmation, compare with the source, then approve.

## Next step

If this works twice on low-stakes items, widen the scope one tool or one alert rule at a time; disconnect anything unused.

## Worked example

Concrete case: meeting notes with six actions, two without owners, one due before the next stand-up on Monday. The request that works here is one complete message, not a drip of corrections:

> "Task: Client meeting prep brief. Details: Client name and meeting time, plus who may be contacted and what must never happen without your yes. Concrete situation: meeting notes with six actions, two without owners, one due before the next stand-up on Monday. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Caddy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. The finished artefact you should be holding is: A reply containing a short brief: last thread, open items, documents, with anything uncertain flagged rather than guessed. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **This skill's own watch-out — mixing two clients with similar names.** Recovery: pause before acting, go back to the primary source named in this skill, and re-approve the corrected version rather than improvising.
- **Actions are captured without owners or dates, so the list looks complete and nothing moves.** Recovery: refuse ownerless actions: assign a name and a date in the thread, or record it as a wish, not a task.
- **Employer-confidential detail (client names, figures, internal plans) is pasted into a personal agent thread.** Recovery: redact names and numbers before sending, or keep the task inside approved work tools entirely.
- **A follow-up cadence nags a client or colleague faster than the relationship allows.** Recovery: set the silence threshold and tone explicitly, approve each chase, and stop at the agreed number of attempts.

## Verification checklist

- [ ] Done-evidence exists and is stored outside the thread: A reply containing a short brief: last thread, open items, documents, with anything uncertain flagged rather than guessed.
- [ ] Every constraint in the request (Client name and meeting time, plus who may be contacted and what must never happen without your yes) is visibly respected in the result, not just acknowledged.
- [ ] Every action has an owner and a date, and the list matches the source notes.
- [ ] No confidential name or figure appears in anything sent outside work tools.
- [ ] Nothing was sent, booked, paid, cancelled or shared beyond what was explicitly approved.

## Safety boundaries

- Confidential employer or client material stays out of personal-agent threads unless policy explicitly allows it.
- Messages to clients, managers or colleagues are approved word for word before sending.
- Figures quoted to third parties are checked against the source system, not the agent's summary.
- Caddy sees threads that include Caddy, not unrelated conversations; connected-app data is not pulled into group chats.

## Documented capabilities used here

This skill rests on documented Caddy behaviour: meeting notes turned into actions with owners and dates. See [Caddy capabilities](../../capabilities.md) for the full documented set and [Caddy safety and privacy](../../safety-and-privacy.md) for the boundaries summarised above. Vendor claims were reported, not independently tested, when checked on 2026-12-25. NOT VERIFIED for this skill: WhatsApp versus iMessage/RCS availability by region and carrier; whether every named integration is available to every account; and beta behaviour staying stable between runs; and the reliability of this exact workflow end-to-end, which only a low-stakes first run on your own case can establish.
