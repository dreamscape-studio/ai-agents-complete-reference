---
name: caddy-job-application-follow-up-cadence
description: Job-application follow-up cadence with Caddy in iMessage, RCS or WhatsApp, with approval before sensitive actions.
---

# Job-application follow-up cadence

> Unofficial original material for using Caddy, checked 2026-12-25. Documented capabilities only; anything beyond official pages is marked NOT VERIFIED. See [../../sources.md](../../sources.md).

## When this helps

Use this when applications sent, silence after. The win is not speed alone; it is that the detail stops living only in a thread you must remember to re-read.

## What to give Caddy

Provide company, role, sent date. One text with the outcome, the window and the constraint beats five fragments sent over an hour.

## Expected result

Caddy should return follow-up drafts at sensible intervals. Check names, dates, timezones and totals before you approve anything that sends, invites or spends.

## Watch out

The main failure mode is following up after a rejection already arrived. If the reply is ambiguous, ask Caddy to restate what it will do before it does it.

## Try this text

"Handle job-application follow-up cadence: use company, role, sent date; show me follow-up drafts at sensible intervals before any sending, inviting or ordering."

## Worked example

Concrete case: a 45-minute slot to place between Tuesday 10:00 and Thursday 16:00 Berlin time, avoiding the 15:30 school run, deadline Friday 17:00. The request that works here is one complete message, not a drip of corrections:

> "Task: Job-application follow-up cadence. Details: company, role, sent date. Concrete situation: a 45-minute slot to place between Tuesday 10:00 and Thursday 16:00 Berlin time, avoiding the 15:30 school run, deadline Friday 17:00. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Caddy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. The finished artefact you should be holding is: follow-up drafts at sensible intervals. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **This skill's own watch-out — following up after a rejection already arrived.** Recovery: pause before acting, go back to the primary source named in this skill, and re-approve the corrected version rather than improvising.
- **A time is promised before availability is actually checked, creating a double-booking that surfaces in front of the other party.** Recovery: check the calendar first, offer windows rather than a single time, and confirm the created event back in the thread.
- **A reminder repeats on a fixed cadence long after the underlying task changed, training everyone to ignore it.** Recovery: attach a review date to every recurring item and cancel or re-scope it when the task moves.
- **Timezone or daylight-saving shifts move a meeting by an hour without anyone noticing.** Recovery: state the timezone in every invite and re-confirm the first meeting after a clock change.

## Verification checklist

- [ ] Done-evidence exists and is stored outside the thread: follow-up drafts at sensible intervals.
- [ ] Every constraint in the request (company, role, sent date) is visibly respected in the result, not just acknowledged.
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
