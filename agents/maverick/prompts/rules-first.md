# Rules-first opening prompt

[All agents](../../README.md) | [Repository home](../../../README.md) | [Maverick overview](../README.md)

This prompt is built for one Maverick-specific job: approval rules, budget ceiling and time zone stated before any task. It assumes the permission-first model reported for Maverick — drafts and summaries flow freely, while sending, booking and paying wait for your explicit approval.
## The Maverick context

Maverick is reached by texting — iMessage with no app download and no separate account, or Telegram through your own bot set up from the web app, per the official messages page. Reporting describes planning, booking, research, scheduling, reminders and follow-ups, group-chat coordination, and hundreds of integrations including Gmail, Slack and Discord; the exact catalogue is NOT VERIFIED. The free beta and the EUR 27 Pro tier (500 tasks, 20 connected apps, scheduled tasks, memory) are reported figures checked 2026-12-25, not a confirmed live price list.

## Workflow

1. State the outcome and constraints in one message, naming people, dates, time zone and any budget ceiling relevant to approval rules, budget ceiling and time zone stated before any task.
2. Ask Maverick to draft, summarise or propose first. Read-only work should never need an approval prompt; if one appears, ask why.
3. When the approval prompt arrives, check recipient or counterparty, exact wording or item, date and time, and amount before replying yes.
4. If anything is off, reply with the single correction needed rather than restarting the whole task.
5. Ask for a closing confirmation of what was actually sent, booked, paid or changed, and keep it with your records.

## Example message

```text
Help me with approval rules, budget ceiling and time zone stated before any task. Draft or propose first, show me the exact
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

---
Unofficial community reference, checked 2026-12-25. Not affiliated with Maverick or its maker. Original writing under the repository MIT licence.

## Copy-ready prompt

```text
Help me with rules first.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
