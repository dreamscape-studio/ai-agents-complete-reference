---
name: human-review-optout
description: "Human Review Optout skill."
---

# Opting out of human review for improvement

[All agents](../../README.md) | [Repository home](../../../README.md) | [Maverick overview](../README.md)

Use this skill when the task is the contact@usemaverick.io route and what it does not switch off. Maverick lives in your texts (iMessage officially, Telegram via your own bot), so everything here is phrased as short messages you can actually send.
## The Maverick context

Maverick is reached by texting — iMessage with no app download and no separate account, or Telegram through your own bot set up from the web app, per the official messages page. Reporting describes planning, booking, research, scheduling, reminders and follow-ups, group-chat coordination, and hundreds of integrations including Gmail, Slack and Discord; the exact catalogue is NOT VERIFIED. The free beta and the EUR 27 Pro tier (500 tasks, 20 connected apps, scheduled tasks, memory) are reported figures checked 2026-12-25, not a confirmed live price list.

## Workflow

1. State the outcome and constraints in one message, naming people, dates, time zone and any budget ceiling relevant to the contact@usemaverick.io route and what it does not switch off.
2. Ask Maverick to draft, summarise or propose first. Read-only work should never need an approval prompt; if one appears, ask why.
3. When the approval prompt arrives, check recipient or counterparty, exact wording or item, date and time, and amount before replying yes.
4. If anything is off, reply with the single correction needed rather than restarting the whole task.
5. Ask for a closing confirmation of what was actually sent, booked, paid or changed, and keep it with your records.

## Example message

```text
Help me with the contact@usemaverick.io route and what it does not switch off. Draft or propose first, show me the exact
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

Scenario: three connected services where one was linked months ago for a single task and never reviewed since. The job is opting out of human review for improvement. Hand Maverick the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- The material behind "opting out of human review for improvement", gathered before the request is sent
- Plus, stated up front: the current connection list, what each connection can read versus write, and which are still used weekly.

Request: "Opting out of human review for improvement. Constraints: the current connection list, what each connection can read versus write, and which are still used weekly. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: The closing confirmation matches what you approved, field for field, produced for the Monday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — approving from a lock-screen glance; the prompt deserves the same reading as the message it authorises.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **A connection granted for reading quietly carries write or send scope, so a summary task can change shared data.** Recovery: downgrade to the narrowest scope that still does the job, or disconnect and reconnect read-only.
- **Revoking access in the agent leaves the grant alive in the provider's own settings.** Recovery: revoke on both sides and confirm in the provider's security page that the grant is gone.
- **A new integration is connected to solve one task and then forgotten with broad scope.** Recovery: log it in your connection register with a review date the day it is connected.

## Verification checklist

- [ ] The evidence this skill promises actually exists: the closing confirmation matches what you approved, field for field.
- [ ] The middle step was really done, not skipped: "when the approval prompt arrives, check recipient or counterparty, exact wording or item, date and time, and amount before replying yes".
- [ ] The connection register matches the provider-side grants, one for one.
- [ ] Each remaining connection's scope is the narrowest that does its job.
- [ ] Revoked grants no longer appear in the provider's security settings.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Connect one account at a time, read-only first; write scope is earned by a named task, not granted by default.
- Passwords and one-time codes are never typed into chat to 'help' a connection along.
- Anything you stop using is disconnected, not merely ignored.
- Maverick-specific boundary: the permission prompt is the control, so approval fatigue is the risk — read recipient, amount, date and wording on every prompt, and keep payments and messages to employers, family and officials in a slow lane. In group chats, other participants' messages are processed, so tell the group Maverick is present; limited human review for product improvement can be opted out of by email (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

No capability row in [Maverick capabilities](../../capabilities.md) names this exact job, so treat the agent's ability to do it end-to-end as NOT VERIFIED and confirm it in official sources before relying on it. The safety rules above follow [Maverick safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Maverick sources.
---
Unofficial community reference, checked 2026-12-25. Not affiliated with Maverick or its maker. Original writing under the repository MIT licence.
