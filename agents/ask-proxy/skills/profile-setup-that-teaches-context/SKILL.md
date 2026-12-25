---
name: ask-proxy-profile-setup-that-teaches-context
description: Profile setup that teaches context with Ask Proxy, the SMS personal agent that anticipates needs. Use for the roughly 20-minute profile covering life stage, location, priorities, value of time and decision style.
---

# Ask Proxy — Profile setup that teaches context

[Category index](../README.md) | [Ask Proxy overview](../../README.md) | [Sources](../../sources.md)

> Original community material for Ask Proxy, checked 2026-12-25. Unofficial; not affiliated with Peacock Parent, Inc. Vendor claims are reported, not independently tested. NOT VERIFIED means unconfirmed from official/public sources on the check date.

## Focus
The roughly 20-minute profile covering life stage, location, priorities, value of time and decision style.

## Use it when
- The need is real and dated, not hypothetical: Ask Proxy is documented as a text-first assistant that anticipates needs and replies with one clear next step, so a concrete situation gets a concrete answer.
- You can state constraints in one short text, voice memo, screenshot or photo — the documented input types — rather than expecting it to scan your email or other messages, which the vendor says it does not do.
- A proactive nudge would help: give the date and the lead time you want, because thinking ahead is the product's stated purpose.

## Inputs to include
household members and ages, city, work pattern, budget comfort, decisions you hate

## What good output looks like
a profile summary you can correct by text before proactive nudges begin. If the reply is a long generic list, text back asking for the single best next step for your profile, budget and deadline — that one-step style is the documented promise.

## Steps
1. Send the request as one text (or voice memo/photo) with the inputs above and the date that matters.
2. Ask explicitly for the lead time of any proactive follow-up, for example a week before a birthday or two days before a trip.
3. Check facts that cost money or affect safety — prices, hours, deadlines, medical or legal points — at the primary source.
4. Act, then tell Ask Proxy what you decided so its remembered context stays accurate.
5. If nudges are too frequent, too late or off-topic, say so in plain words and restate the cadence you want.

## Watch out
do not share passwords, account numbers or identity documents in SMS

## Worked example

Concrete case: three connected accounts of which only one has been used in the last month, plus a keep-private list covering salary and one client name. The request that works here is one complete message, not a drip of corrections:

> "Task: The roughly 20-minute profile covering life stage, location, priorities, value of time and decision style. Details: household members and ages, city, work pattern, budget comfort, decisions you hate. Concrete situation: three connected accounts of which only one has been used in the last month, plus a keep-private list covering salary and one client name. Show me the proposed next step before anything is sent, booked, paid or shared, and tell me what evidence will prove it is done."

A good reply from Ask Proxy restates the binding constraints from that message, proposes one next step rather than a menu, and names the evidence up front. The finished artefact you should be holding is: a profile summary you can correct by text before proactive nudges begin. If the reply is a generic list that could have been written without your details, it has failed this skill's test — reply with the single constraint it ignored and ask for the one best next step for this case.

## Failure modes and recovery

- **This skill's own watch-out — do not share passwords, account numbers or identity documents in SMS.** Recovery: pause before acting, go back to the primary source named in this skill, and re-approve the corrected version rather than improvising.
- **Access granted for one task quietly persists and widens, so the agent can read far more than the job needs.** Recovery: audit connected tools monthly, disconnect anything unused, and prefer read-only or narrow scopes.
- **Stale profile or memory detail is repeated to other people or used to personalise decisions.** Recovery: correct the record explicitly in the thread and confirm the correction back; do not assume it was absorbed.
- **Deletion or export is assumed to work because a settings page exists, without ever being tested.** Recovery: request the export or deletion once on low-stakes data and verify what actually comes back or disappears.

## Verification checklist

- [ ] Done-evidence exists and is stored outside the thread: a profile summary you can correct by text before proactive nudges begin.
- [ ] Every constraint in the request (household members and ages, city, work pattern, budget comfort, decisions you hate) is visibly respected in the result, not just acknowledged.
- [ ] The connected-tools list matches what you intended to connect, nothing extra.
- [ ] A correction or deletion was confirmed back, not merely requested.
- [ ] Nothing was sent, booked, paid, cancelled or shared beyond what was explicitly approved.

## Safety boundaries

- Passwords, one-time codes, full card numbers and identity documents never enter any thread, whatever asks for them.
- Least privilege by default: one account at a time, narrow scopes, revoke on disuse.
- Retention, training use and subprocessors that are not documented are treated as unknown, not as safe.
- Ask Proxy is documented as advice and nudges, not execution: you perform every booking, purchase and message to another person yourself.

## Documented capabilities used here

This skill rests on documented Ask Proxy behaviour: profile-based personalisation and remembered conversation context. See [Ask Proxy capabilities](../../capabilities.md) for the full documented set and [Ask Proxy safety and privacy](../../safety-and-privacy.md) for the boundaries summarised above. Vendor claims were reported, not independently tested, when checked on 2026-12-25. NOT VERIFIED for this skill: booking, purchasing, paying bills or messaging other people on your behalf; shared household accounts; languages beyond English; calendar write access; and data retention/deletion mechanics; and the reliability of this exact workflow end-to-end, which only a low-stakes first run on your own case can establish.
