---
name: caddy-follow-up-tracking-after-silence
description: Follow-up tracking after silence with Caddy in iMessage, RCS or WhatsApp, with approval before sensitive actions.
---

# Follow-up tracking after silence

> Unofficial original material for using Caddy, checked 2026-12-25. Documented capabilities only; anything beyond official pages is marked NOT VERIFIED. See [../../sources.md](../../sources.md).

## The problem

You emailed and heard nothing is exactly the scattered-information problem Caddy is documented to address: calendars and conversations turned into actionable items.

## Setup

Start in your private Caddy thread unless everyone affected is in the group. Have who, what, and when silence becomes overdue ready; connect a tool only if the task truly needs its data.

## Workflow

1. State the outcome in one sentence.
2. Add constraints and the approval gate.
3. Review a nudge draft at the overdue point, sent only if approved.
4. Approve, edit, or stop — silence is not approval.

## Failure mode

Guard against nudging someone who already replied in another channel. Beta behaviour varies; verify the first few runs against the source.

## Done when

You can point to a nudge draft at the overdue point, sent only if approved and confirm it matches the source material.

## Worked example

Concrete case: a 45-minute slot to place between Tuesday 10:00 and Thursday 16:00 Berlin time, avoiding the 15:30 school run, deadline Friday 17:00. The request that works here is one complete message, not a drip of corrections:

> "Task: Follow-up tracking after silence. Details: Start in your private Caddy thread unless everyone affected is in the group. Have who, what, and when silence; connect a tool only if the task truly needs its data. Concrete situation: a 45-minute slot to place between Tuesday 10:00 and Thursday 16:00 Berlin time, avoiding the 15:30 school run, deadline Friday 17:00. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Caddy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. It follows the skill's own sequence — in particular: review a nudge draft at the overdue point, sent only if approved. The finished artefact you should be holding is: You can point to a nudge draft at the overdue point, sent only if approved and confirm it matches the source material. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **This skill's own watch-out — guard against nudging someone who already replied in another channel. Beta behaviour varies; verify the first few runs against the source.** Recovery: pause before acting, go back to the primary source named in this skill, and re-approve the corrected version rather than improvising.
- **A time is promised before availability is actually checked, creating a double-booking that surfaces in front of the other party.** Recovery: check the calendar first, offer windows rather than a single time, and confirm the created event back in the thread.
- **A reminder repeats on a fixed cadence long after the underlying task changed, training everyone to ignore it.** Recovery: attach a review date to every recurring item and cancel or re-scope it when the task moves.
- **Timezone or daylight-saving shifts move a meeting by an hour without anyone noticing.** Recovery: state the timezone in every invite and re-confirm the first meeting after a clock change.

## Verification checklist

- [ ] Done-evidence exists and is stored outside the thread: You can point to a nudge draft at the overdue point, sent only if approved and confirm it matches the source material.
- [ ] Every constraint in the request (Start in your private Caddy thread unless everyone affected is in the group. Have who, what, and when silence; connect a tool only if the task truly needs its data) is visibly respected in the result, not just acknowledged.
- [ ] The created or moved event shows the approved time, timezone and attendees.
- [ ] Every recurring item has a review date and an owner.
- [ ] Nothing was sent, booked, paid, cancelled or shared beyond what was explicitly approved.

## Safety boundaries

- Invites are created or moved only after approval when other people are affected; a silent reschedule is a broken promise.
- Calendar details (titles, attendees, locations) are not pasted into group threads or shared beyond attendees.
- The connected calendar stays the record of truth; the chat thread is never the only copy of a commitment.
- Caddy sees threads that include Caddy, not unrelated conversations; connected-app data is not pulled into group chats.

## Documented capabilities used here

This skill rests on documented Caddy behaviour: follow-up tracking when silence becomes overdue. See [Caddy capabilities](../../capabilities.md) for the full documented set and [Caddy safety and privacy](../../safety-and-privacy.md) for the boundaries summarised above. Vendor claims were reported, not independently tested, when checked on 2026-12-25. NOT VERIFIED for this skill: WhatsApp versus iMessage/RCS availability by region and carrier; whether every named integration is available to every account; and beta behaviour staying stable between runs; and the reliability of this exact workflow end-to-end, which only a low-stakes first run on your own case can establish.
