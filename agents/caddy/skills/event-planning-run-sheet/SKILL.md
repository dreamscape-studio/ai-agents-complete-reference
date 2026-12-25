---
name: caddy-event-planning-run-sheet
description: Event planning run-sheet with Caddy in iMessage, RCS or WhatsApp, with approval before sensitive actions.
---

# Event planning run-sheet

> Unofficial original material for using Caddy, checked 2026-12-25. Documented capabilities only; anything beyond official pages is marked NOT VERIFIED. See [../../sources.md](../../sources.md).

## When this helps

Use this when party or community event logistics. The win is not speed alone; it is that the detail stops living only in a thread you must remember to re-read.

## What to give Caddy

Provide date, venue, helpers. One text with the outcome, the window and the constraint beats five fragments sent over an hour.

## Expected result

Caddy should return run-sheet with owners, times and reminders. Check names, dates, timezones and totals before you approve anything that sends, invites or spends.

## Watch out

The main failure mode is single point of failure with no backup owner. If the reply is ambiguous, ask Caddy to restate what it will do before it does it.

## Try this text

"Handle event planning run-sheet: use date, venue, helpers; show me run-sheet with owners, times and reminders before any sending, inviting or ordering."

## Worked example

Concrete case: a 9-year-old's birthday next Saturday, $35 budget, loves drawing, gift needed by Friday evening. The request that works here is one complete message, not a drip of corrections:

> "Task: Event planning run-sheet. Details: date, venue, helpers. Concrete situation: a 9-year-old's birthday next Saturday, $35 budget, loves drawing, gift needed by Friday evening. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Caddy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. The finished artefact you should be holding is: run-sheet with owners, times and reminders. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **This skill's own watch-out — single point of failure with no backup owner.** Recovery: pause before acting, go back to the primary source named in this skill, and re-approve the corrected version rather than improvising.
- **A suggestion ignores a stated constraint (budget, allergy, age, travel time) because the constraint was mentioned once and never restated.** Recovery: restate the binding constraints in the request itself and reject any option that breaks one, saying which.
- **A date is remembered but the lead time is not, so the nudge arrives when the good options are already gone.** Recovery: set the lead time explicitly (a week for gifts, two days for packing) and react to the first nudge so cadence can be tuned.
- **The plan depends on another adult who was never actually asked, and collapses on the day.** Recovery: name the owner of each part, confirm with the humans involved, and keep a fallback that needs nobody else.

## Verification checklist

- [ ] Done-evidence exists and is stored outside the thread: run-sheet with owners, times and reminders.
- [ ] Every constraint in the request (date, venue, helpers) is visibly respected in the result, not just acknowledged.
- [ ] The chosen option respects every stated constraint: budget, date, age, travel time.
- [ ] Each part of the plan has a named human owner who has agreed.
- [ ] Nothing was sent, booked, paid, cancelled or shared beyond what was explicitly approved.

## Safety boundaries

- Children's photos, school names, routines and health detail are shared sparingly and never in group threads.
- Advice on parenting, relationships or habits is general information, not professional guidance; safety issues go to qualified humans.
- Other people's addresses and details are cropped out of screenshots before sending.
- Caddy sees threads that include Caddy, not unrelated conversations; connected-app data is not pulled into group chats.

## Documented capabilities used here

This skill rests on documented Caddy behaviour: reminders, proactive check-ins and approval before sensitive actions in iMessage, RCS or WhatsApp. See [Caddy capabilities](../../capabilities.md) for the full documented set and [Caddy safety and privacy](../../safety-and-privacy.md) for the boundaries summarised above. Vendor claims were reported, not independently tested, when checked on 2026-12-25. NOT VERIFIED for this skill: WhatsApp versus iMessage/RCS availability by region and carrier; whether every named integration is available to every account; and beta behaviour staying stable between runs; and the reliability of this exact workflow end-to-end, which only a low-stakes first run on your own case can establish.
