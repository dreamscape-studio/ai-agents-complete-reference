---
name: subscription-audit
description: "Subscription Audit skill."
---

# Auditing subscriptions before cancelling any

[All agents](../../README.md) | [Repository home](../../../README.md) | [Maverick overview](../README.md)

This skill is built for one Maverick-specific job: listing renewals and amounts first, cancelling one at a time with confirmations kept. It assumes the permission-first model reported for Maverick — drafts and summaries flow freely, while sending, booking and paying wait for your explicit approval.
## The Maverick context

Maverick is reached by texting — iMessage with no app download and no separate account, or Telegram through your own bot set up from the web app, per the official messages page. Reporting describes planning, booking, research, scheduling, reminders and follow-ups, group-chat coordination, and hundreds of integrations including Gmail, Slack and Discord; the exact catalogue is NOT VERIFIED. The free beta and the EUR 27 Pro tier (500 tasks, 20 connected apps, scheduled tasks, memory) are reported figures checked 2026-12-25, not a confirmed live price list.

## Workflow

1. State the outcome and constraints in one message, naming people, dates, time zone and any budget ceiling relevant to listing renewals and amounts first, cancelling one at a time with confirmations kept.
2. Ask Maverick to draft, summarise or propose first. Read-only work should never need an approval prompt; if one appears, ask why.
3. When the approval prompt arrives, check recipient or counterparty, exact wording or item, date and time, and amount before replying yes.
4. If anything is off, reply with the single correction needed rather than restarting the whole task.
5. Ask for a closing confirmation of what was actually sent, booked, paid or changed, and keep it with your records.

## Example message

```text
Help me with listing renewals and amounts first, cancelling one at a time with confirmations kept. Draft or propose first, show me the exact
details, and wait for my explicit yes before sending, booking,
paying or changing anything shared.
```

## Pitfalls specific to this task

- Approving from a lock-screen glance; the prompt deserves the same reading as the message it authorises.
- Assuming a reported integration or limit is current; verify in-product, especially the connected-app count against the reported 20-app Pro cap.
- Letting group-chat convenience outrun consent; other participants' messages are processed when Maverick sits in the chat.
- Forgetting that follow-ups and scheduled tasks (Pro, as reported) keep acting after you stop watching; give every recurring task a stop condition.

## Verification

- The closing confirmation matches what you approved, field for field.
- Any external effect (sent message, booking, payment, shared-file change) is visible in the provider's own app or email.
- Task usage and connected apps remain within the limits you planned for.
- Anything you could not verify is noted as NOT VERIFIED in your own log rather than assumed.

## Worked example

Scenario: a EUR 42 charge from a vendor you half-recognise, due Monday, with the receipt sitting in email. The job is listing renewals and amounts first, cancelling one at a time with confirmations kept. Hand Maverick the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- The material behind "listing renewals and amounts first, cancelling one at a time with confirmations kept", gathered before the request is sent
- Plus, stated up front: the exact amount, currency, due date and the account it would leave.

Request: "Listing renewals and amounts first, cancelling one at a time with confirmations kept. Constraints: the exact amount, currency, due date and the account it would leave. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: The closing confirmation matches what you approved, field for field, produced for the Monday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — approving from a lock-screen glance; the prompt deserves the same reading as the message it authorises.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The amount in the summary is rounded or in the wrong currency, so approval is given for a different sum than the one charged.** Recovery: stop before approving, demand the unrounded figure with currency and fees itemised, and re-approve only the corrected total.
- **A recurring charge is treated as one-off, so cancelling or approving once silently repeats next cycle.** Recovery: ask explicitly whether it renews, on what date, and record the renewal date in your own calendar before deciding.
- **The agent reports success from its own summary while the provider still shows the charge pending or failed.** Recovery: check the provider or bank view directly; treat the task as open until the provider-side status matches.

## Verification checklist

- [ ] The evidence this skill promises actually exists: the closing confirmation matches what you approved, field for field.
- [ ] The middle step was really done, not skipped: "when the approval prompt arrives, check recipient or counterparty, exact wording or item, date and time, and amount before replying yes".
- [ ] The amount, currency and recipient match the source document digit for digit.
- [ ] Whether the charge recurs, and its next date, is stated explicitly.
- [ ] The provider-side record (bank, store or billing page) shows the same status the agent reported.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Never approve a payment whose total, currency and recipient are not all shown in the same prompt.
- Set a hard ceiling for this skill in advance; anything above it is decided by you outside the chat, not negotiated inside it.
- Card numbers, bank logins and one-time codes never enter the conversation, even if the agent asks to 'just confirm' them.
- Maverick-specific boundary: the permission prompt is the control, so approval fatigue is the risk — read recipient, amount, date and wording on every prompt, and keep payments and messages to employers, family and officials in a slow lane. In group chats, other participants' messages are processed, so tell the group Maverick is present; limited human review for product improvement can be opted out of by email (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

This skill sits on documented Maverick capability: permission-before-action for sending, booking and paying (reported) (see [capabilities](../../capabilities.md)). The safety rules above follow [Maverick safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Maverick sources.
---
Unofficial community reference, checked 2026-12-25. Not affiliated with Maverick or its maker. Original writing under the repository MIT licence.
