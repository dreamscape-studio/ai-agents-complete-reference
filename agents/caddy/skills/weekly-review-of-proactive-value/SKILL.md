---
name: caddy-weekly-review-of-proactive-value
description: Weekly review of proactive value with Caddy in iMessage, RCS or WhatsApp, with approval before sensitive actions.
---

# Weekly review of proactive value

> Unofficial original material for using Caddy, checked 2026-12-25. Documented capabilities only; anything beyond official pages is marked NOT VERIFIED. See [../../sources.md](../../sources.md).

## Goal

Turn alerts accumulate without a verdict into a keep/tune/stop decision per alert rule, without opening another app or inbox.

## Inputs that matter

The week's proactive texts and outcomes. Missing inputs are the usual cause of a confident wrong answer, so name the source explicitly.

## Approval points

Sending email, creating invites, changing data and placing orders are documented approval points. Keep them that way even after early successes.

## Risk note

Keeping noisy rules out of habit is the risk to design around: ask for the evidence (time, link, total, draft) in the same reply.

## Refinement loop

After the first run, tell Caddy what was noise and what was missing. Proactive help only stays welcome if its thresholds match your life.

## Worked example

Concrete case: a 45-minute slot to place between Tuesday 10:00 and Thursday 16:00 Berlin time, avoiding the 15:30 school run, deadline Friday 17:00. The request that works here is one complete message, not a drip of corrections:

> "Task: Weekly review of proactive value. Details: The week's proactive texts and outcomes. Missing inputs are the usual cause of a confident wrong answer, so. Concrete situation: a 45-minute slot to place between Tuesday 10:00 and Thursday 16:00 Berlin time, avoiding the 15:30 school run, deadline Friday 17:00. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Caddy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. The finished artefact you should be holding is: a result you can check against the source in under a minute. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **A time is promised before availability is actually checked, creating a double-booking that surfaces in front of the other party.** Recovery: check the calendar first, offer windows rather than a single time, and confirm the created event back in the thread.
- **A reminder repeats on a fixed cadence long after the underlying task changed, training everyone to ignore it.** Recovery: attach a review date to every recurring item and cancel or re-scope it when the task moves.
- **Timezone or daylight-saving shifts move a meeting by an hour without anyone noticing.** Recovery: state the timezone in every invite and re-confirm the first meeting after a clock change.

## Verification checklist

- [ ] Every constraint in the request (The week's proactive texts and outcomes. Missing inputs are the usual cause of a confident wrong answer, so) is visibly respected in the result, not just acknowledged.
- [ ] The created or moved event shows the approved time, timezone and attendees.
- [ ] Every recurring item has a review date and an owner.
- [ ] Nothing was sent, booked, paid, cancelled or shared beyond what was explicitly approved.

## Safety boundaries

- Invites are created or moved only after approval when other people are affected; a silent reschedule is a broken promise.
- Calendar details (titles, attendees, locations) are not pasted into group threads or shared beyond attendees.
- The connected calendar stays the record of truth; the chat thread is never the only copy of a commitment.
- Caddy sees threads that include Caddy, not unrelated conversations; connected-app data is not pulled into group chats.

## Documented capabilities used here

This skill rests on documented Caddy behaviour: proactive check-ins and a daily brief / wrap-up. See [Caddy capabilities](../../capabilities.md) for the full documented set and [Caddy safety and privacy](../../safety-and-privacy.md) for the boundaries summarised above. Vendor claims were reported, not independently tested, when checked on 2026-12-25. NOT VERIFIED for this skill: WhatsApp versus iMessage/RCS availability by region and carrier; whether every named integration is available to every account; and beta behaviour staying stable between runs; and the reliability of this exact workflow end-to-end, which only a low-stakes first run on your own case can establish.
