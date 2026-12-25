---
name: caddy-disconnect-and-data-hygiene-review
description: Disconnect and data-hygiene review with Caddy in iMessage, RCS or WhatsApp, with approval before sensitive actions.
---

# Disconnect and data-hygiene review

> Unofficial original material for using Caddy, checked 2026-12-25. Documented capabilities only; anything beyond official pages is marked NOT VERIFIED. See [../../sources.md](../../sources.md).

## Scenario

Integrations accumulated over months. You text Caddy instead of copying details between apps.

## What good looks like

A reply containing unused tools disconnected, settings reviewed, with anything uncertain flagged rather than guessed.

## What to include

Connected-tools list, plus who may be contacted and what must never happen without your yes.

## What can go wrong

Disconnecting a tool a live reminder depends on. The fix is boring and effective: read the confirmation, compare with the source, then approve.

## Next step

If this works twice on low-stakes items, widen the scope one tool or one alert rule at a time; disconnect anything unused.

## Worked example

Concrete case: three connected accounts of which only one has been used in the last month, plus a keep-private list covering salary and one client name. The request that works here is one complete message, not a drip of corrections:

> "Task: Disconnect and data-hygiene review. Details: Connected-tools list, plus who may be contacted and what must never happen without your yes. Concrete situation: three connected accounts of which only one has been used in the last month, plus a keep-private list covering salary and one client name. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Caddy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. The finished artefact you should be holding is: A reply containing unused tools disconnected, settings reviewed, with anything uncertain flagged rather than guessed. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **This skill's own watch-out — disconnecting a tool a live reminder depends on.** Recovery: pause before acting, go back to the primary source named in this skill, and re-approve the corrected version rather than improvising.
- **Access granted for one task quietly persists and widens, so the agent can read far more than the job needs.** Recovery: audit connected tools monthly, disconnect anything unused, and prefer read-only or narrow scopes.
- **Stale profile or memory detail is repeated to other people or used to personalise decisions.** Recovery: correct the record explicitly in the thread and confirm the correction back; do not assume it was absorbed.
- **Deletion or export is assumed to work because a settings page exists, without ever being tested.** Recovery: request the export or deletion once on low-stakes data and verify what actually comes back or disappears.

## Verification checklist

- [ ] Done-evidence exists and is stored outside the thread: A reply containing unused tools disconnected, settings reviewed, with anything uncertain flagged rather than guessed.
- [ ] Every constraint in the request (Connected-tools list, plus who may be contacted and what must never happen without your yes) is visibly respected in the result, not just acknowledged.
- [ ] The connected-tools list matches what you intended to connect, nothing extra.
- [ ] A correction or deletion was confirmed back, not merely requested.
- [ ] Nothing was sent, booked, paid, cancelled or shared beyond what was explicitly approved.

## Safety boundaries

- Passwords, one-time codes, full card numbers and identity documents never enter any thread, whatever asks for them.
- Least privilege by default: one account at a time, narrow scopes, revoke on disuse.
- Retention, training use and subprocessors that are not documented are treated as unknown, not as safe.
- Caddy sees threads that include Caddy, not unrelated conversations; connected-app data is not pulled into group chats.

## Documented capabilities used here

This skill rests on documented Caddy behaviour: reminders, proactive check-ins and approval before sensitive actions in iMessage, RCS or WhatsApp. See [Caddy capabilities](../../capabilities.md) for the full documented set and [Caddy safety and privacy](../../safety-and-privacy.md) for the boundaries summarised above. Vendor claims were reported, not independently tested, when checked on 2026-12-25. NOT VERIFIED for this skill: WhatsApp versus iMessage/RCS availability by region and carrier; whether every named integration is available to every account; and beta behaviour staying stable between runs; and the reliability of this exact workflow end-to-end, which only a low-stakes first run on your own case can establish.
