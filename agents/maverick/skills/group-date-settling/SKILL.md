---
name: group-date-settling
description: "Group Date Settling skill."
---

# Settling a group date with Maverick

[All agents](../../README.md) | [Repository home](../../../README.md) | [Maverick overview](../README.md)

This skill is built for one Maverick-specific job: availability polling inside an iMessage group chat until two options remain. It assumes the permission-first model reported for Maverick — drafts and summaries flow freely, while sending, booking and paying wait for your explicit approval.
## The Maverick context

Maverick is reached by texting — iMessage with no app download and no separate account, or Telegram through your own bot set up from the web app, per the official messages page. Reporting describes planning, booking, research, scheduling, reminders and follow-ups, group-chat coordination, and hundreds of integrations including Gmail, Slack and Discord; the exact catalogue is NOT VERIFIED. The free beta and the EUR 27 Pro tier (500 tasks, 20 connected apps, scheduled tasks, memory) are reported figures checked 2026-12-25, not a confirmed live price list.

## Workflow

1. State the outcome and constraints in one message, naming people, dates, time zone and any budget ceiling relevant to availability polling inside an iMessage group chat until two options remain.
2. Ask Maverick to draft, summarise or propose first. Read-only work should never need an approval prompt; if one appears, ask why.
3. When the approval prompt arrives, check recipient or counterparty, exact wording or item, date and time, and amount before replying yes.
4. If anything is off, reply with the single correction needed rather than restarting the whole task.
5. Ask for a closing confirmation of what was actually sent, booked, paid or changed, and keep it with your records.

## Example message

```text
Help me with availability polling inside an iMessage group chat until two options remain. Draft or propose first, show me the exact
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

Scenario: a message to Priya about moving Thursday's 17:45 plan, where the wording matters because Priya has already rearranged once. The job is availability polling inside an iMessage group chat until two options remain. Hand Maverick the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- The material behind "availability polling inside an iMessage group chat until two options remain", gathered before the request is sent
- Plus, stated up front: the exact recipient, the one fact that must land, and anything that must not be promised.

Request: "Availability polling inside an iMessage group chat until two options remain. Constraints: the exact recipient, the one fact that must land, and anything that must not be promised. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: The closing confirmation matches what you approved, field for field, produced for the Thursday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — approving from a lock-screen glance; the prompt deserves the same reading as the message it authorises.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The draft is polite but commits you to a date, price or favour you never approved.** Recovery: strike the commitment, resend only the approved wording, and note the over-commitment pattern for the next draft.
- **The message goes to the wrong thread or a same-named contact.** Recovery: confirm recipient identity (number or handle, not just display name) in the approval step; if sent, correct it in the same thread immediately.
- **A reply is summarised as agreement when the contact actually asked a question or hedged.** Recovery: ask for the contact's exact words before acting on the supposed agreement.

## Verification checklist

- [ ] The evidence this skill promises actually exists: the closing confirmation matches what you approved, field for field.
- [ ] The middle step was really done, not skipped: "when the approval prompt arrives, check recipient or counterparty, exact wording or item, date and time, and amount before replying yes".
- [ ] Recipient identity was confirmed beyond display name.
- [ ] The sent text matches the approved text word for word.
- [ ] Any reply relied on is quoted, not paraphrased.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Nothing is sent in your name without you seeing the exact final wording and recipient together.
- Contacts are told when an assistant is writing or calling for you where the relationship makes that material.
- Private details about third parties are not pasted into a thread to 'give context'.
- Maverick-specific boundary: the permission prompt is the control, so approval fatigue is the risk — read recipient, amount, date and wording on every prompt, and keep payments and messages to employers, family and officials in a slow lane. In group chats, other participants' messages are processed, so tell the group Maverick is present; limited human review for product improvement can be opted out of by email (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

This skill sits on documented Maverick capability: group-chat coordination, where other participants' messages are processed (see [capabilities](../../capabilities.md)). The safety rules above follow [Maverick safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Maverick sources.
---
Unofficial community reference, checked 2026-12-25. Not affiliated with Maverick or its maker. Original writing under the repository MIT licence.
