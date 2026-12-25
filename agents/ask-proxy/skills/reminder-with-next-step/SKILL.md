---
name: ask-proxy-reminder-with-next-step
description: Reminder with a next step with Ask Proxy, the SMS personal agent that anticipates needs. Use for turning a bare reminder into a specific action, the product's stated difference.
---

# Ask Proxy — Reminder with a next step

[Category index](../README.md) | [Ask Proxy overview](../../README.md) | [Sources](../../sources.md)

> Original community material for Ask Proxy, checked 2026-12-25. Unofficial; not affiliated with Peacock Parent, Inc. Vendor claims are reported, not independently tested. NOT VERIFIED means unconfirmed from official/public sources on the check date.

## Focus
Turning a bare reminder into a specific action, the product's stated difference.

## Use it when
- The need is real and dated, not hypothetical: Ask Proxy is documented as a text-first assistant that anticipates needs and replies with one clear next step, so a concrete situation gets a concrete answer.
- You can state constraints in one short text, voice memo, screenshot or photo — the documented input types — rather than expecting it to scan your email or other messages, which the vendor says it does not do.
- A proactive nudge would help: give the date and the lead time you want, because thinking ahead is the product's stated purpose.

## Inputs to include
event, deadline, what done looks like, budget or contact

## What good output looks like
a reminder that arrives with a recommendation, not just a ping. If the reply is a long generic list, text back asking for the single best next step for your profile, budget and deadline — that one-step style is the documented promise.

## Steps
1. Send the request as one text (or voice memo/photo) with the inputs above and the date that matters.
2. Ask explicitly for the lead time of any proactive follow-up, for example a week before a birthday or two days before a trip.
3. Check facts that cost money or affect safety — prices, hours, deadlines, medical or legal points — at the primary source.
4. Act, then tell Ask Proxy what you decided so its remembered context stays accurate.
5. If nudges are too frequent, too late or off-topic, say so in plain words and restate the cadence you want.

## Watch out
if the step involves payment, verify price and recipient first

## Worked example

Concrete case: a 45-minute slot to place between Tuesday 10:00 and Thursday 16:00 Berlin time, avoiding the 15:30 school run, deadline Friday 17:00. The request that works here is one complete message, not a drip of corrections:

> "Task: Turning a bare reminder into a specific action, the product's stated difference. Details: event, deadline, what done looks like, budget or contact. Concrete situation: a 45-minute slot to place between Tuesday 10:00 and Thursday 16:00 Berlin time, avoiding the 15:30 school run, deadline Friday 17:00. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Ask Proxy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. The finished artefact you should be holding is: a reminder that arrives with a recommendation, not just a ping. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **This skill's own watch-out — if the step involves payment, verify price and recipient first.** Recovery: pause before acting, go back to the primary source named in this skill, and re-approve the corrected version rather than improvising.
- **A time is promised before availability is actually checked, creating a double-booking that surfaces in front of the other party.** Recovery: check the calendar first, offer windows rather than a single time, and confirm the created event back in the thread.
- **A reminder repeats on a fixed cadence long after the underlying task changed, training everyone to ignore it.** Recovery: attach a review date to every recurring item and cancel or re-scope it when the task moves.
- **Timezone or daylight-saving shifts move a meeting by an hour without anyone noticing.** Recovery: state the timezone in every invite and re-confirm the first meeting after a clock change.

## Verification checklist

- [ ] Done-evidence exists and is stored outside the thread: a reminder that arrives with a recommendation, not just a ping.
- [ ] Every constraint in the request (event, deadline, what done looks like, budget or contact) is visibly respected in the result, not just acknowledged.
- [ ] The created or moved event shows the approved time, timezone and attendees.
- [ ] Every recurring item has a review date and an owner.
- [ ] Nothing was sent, booked, paid, cancelled or shared beyond what was explicitly approved.

## Safety boundaries

- Invites are created or moved only after approval when other people are affected; a silent reschedule is a broken promise.
- Calendar details (titles, attendees, locations) are not pasted into group threads or shared beyond attendees.
- The connected calendar stays the record of truth; the chat thread is never the only copy of a commitment.
- Ask Proxy is documented as advice and nudges, not execution: you perform every booking, purchase and message to another person yourself.

## Documented capabilities used here

This skill rests on documented Ask Proxy behaviour: proactive nudges before birthdays, trips and busy seasons, with the lead time you set. See [Ask Proxy capabilities](../../capabilities.md) for the full documented set and [Ask Proxy safety and privacy](../../safety-and-privacy.md) for the boundaries summarised above. Vendor claims were reported, not independently tested, when checked on 2026-12-25. NOT VERIFIED for this skill: booking, purchasing, paying bills or messaging other people on your behalf; shared household accounts; languages beyond English; calendar write access; and data retention/deletion mechanics; and the reliability of this exact workflow end-to-end, which only a low-stakes first run on your own case can establish.
