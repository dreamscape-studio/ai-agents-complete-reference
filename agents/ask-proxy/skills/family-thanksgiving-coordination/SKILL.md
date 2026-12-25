---
name: ask-proxy-family-thanksgiving-coordination
description: Family Thanksgiving coordination with Ask Proxy, the SMS personal agent that anticipates needs. Use for coordinating dates and hosting format before relatives make other plans.
---

# Ask Proxy — Family Thanksgiving coordination

[Category index](../README.md) | [Ask Proxy overview](../../README.md) | [Sources](../../sources.md)

> Original community material for Ask Proxy, checked 2026-12-25. Unofficial; not affiliated with Peacock Parent, Inc. Vendor claims are reported, not independently tested. NOT VERIFIED means unconfirmed from official/public sources on the check date.

## Focus
Coordinating dates and hosting format before relatives make other plans.

## Use it when
- The need is real and dated, not hypothetical: Ask Proxy is documented as a text-first assistant that anticipates needs and replies with one clear next step, so a concrete situation gets a concrete answer.
- You can state constraints in one short text, voice memo, screenshot or photo — the documented input types — rather than expecting it to scan your email or other messages, which the vendor says it does not do.
- A proactive nudge would help: give the date and the lead time you want, because thinking ahead is the product's stated purpose.

## Inputs to include
guest list, travel distances, dietary needs, chef/potluck/self-host preference

## What good output looks like
one plan plus a message you can send to family yourself. If the reply is a long generic list, text back asking for the single best next step for your profile, budget and deadline — that one-step style is the documented promise.

## Steps
1. Send the request as one text (or voice memo/photo) with the inputs above and the date that matters.
2. Ask explicitly for the lead time of any proactive follow-up, for example a week before a birthday or two days before a trip.
3. Check facts that cost money or affect safety — prices, hours, deadlines, medical or legal points — at the primary source.
4. Act, then tell Ask Proxy what you decided so its remembered context stays accurate.
5. If nudges are too frequent, too late or off-topic, say so in plain words and restate the cadence you want.

## Watch out
do not assume Ask Proxy notified relatives; sending to others is NOT VERIFIED

## Worked example

Concrete case: a 9-year-old's birthday next Saturday, $35 budget, loves drawing, gift needed by Friday evening. The request that works here is one complete message, not a drip of corrections:

> "Task: Coordinating dates and hosting format before relatives make other plans. Details: guest list, travel distances, dietary needs, chef/potluck/self-host preference. Concrete situation: a 9-year-old's birthday next Saturday, $35 budget, loves drawing, gift needed by Friday evening. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Ask Proxy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. The finished artefact you should be holding is: one plan plus a message you can send to family yourself. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **This skill's own watch-out — do not assume Ask Proxy notified relatives; sending to others is NOT VERIFIED.** Recovery: verify it at the official source before relying on it, and keep a fallback that does not depend on it.
- **A suggestion ignores a stated constraint (budget, allergy, age, travel time) because the constraint was mentioned once and never restated.** Recovery: restate the binding constraints in the request itself and reject any option that breaks one, saying which.
- **A date is remembered but the lead time is not, so the nudge arrives when the good options are already gone.** Recovery: set the lead time explicitly (a week for gifts, two days for packing) and react to the first nudge so cadence can be tuned.
- **The plan depends on another adult who was never actually asked, and collapses on the day.** Recovery: name the owner of each part, confirm with the humans involved, and keep a fallback that needs nobody else.

## Verification checklist

- [ ] Done-evidence exists and is stored outside the thread: one plan plus a message you can send to family yourself.
- [ ] Every constraint in the request (guest list, travel distances, dietary needs, chef/potluck/self-host preference) is visibly respected in the result, not just acknowledged.
- [ ] The chosen option respects every stated constraint: budget, date, age, travel time.
- [ ] Each part of the plan has a named human owner who has agreed.
- [ ] Nothing was sent, booked, paid, cancelled or shared beyond what was explicitly approved.

## Safety boundaries

- Children's photos, school names, routines and health detail are shared sparingly and never in group threads.
- Advice on parenting, relationships or habits is general information, not professional guidance; safety issues go to qualified humans.
- Other people's addresses and details are cropped out of screenshots before sending.
- Ask Proxy is documented as advice and nudges, not execution: you perform every booking, purchase and message to another person yourself.

## Documented capabilities used here

This skill rests on documented Ask Proxy behaviour: proactive nudges before birthdays, trips and busy seasons, with the lead time you set. See [Ask Proxy capabilities](../../capabilities.md) for the full documented set and [Ask Proxy safety and privacy](../../safety-and-privacy.md) for the boundaries summarised above. Vendor claims were reported, not independently tested, when checked on 2026-12-25. NOT VERIFIED for this skill: booking, purchasing, paying bills or messaging other people on your behalf; shared household accounts; languages beyond English; calendar write access; and data retention/deletion mechanics; and the reliability of this exact workflow end-to-end, which only a low-stakes first run on your own case can establish.
