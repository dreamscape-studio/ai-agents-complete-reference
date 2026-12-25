# Maverick — safety and privacy

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | **Safety and privacy** | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Maverick or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.


## The permission model — and its limits

Maverick's reported guardrail is asking permission before acting, especially before sending, booking or paying. That is a meaningful control, but it only works if you read prompts. Approval fatigue is the main failure mode: the tenth prompt of the day gets a yes the first one would not. Keep payments and messages to employers, family and officials in a slow lane, whatever the prompt looks like.

Approval to act is not the same as permission to read. Connecting Gmail or Calendar, or adding Maverick to a group chat, grants reading access first; prompts govern what happens next.

## What the official privacy policy says (checked 2026-12-25)

- Operator: DCS DIGITAL SRL. The service covers the website, web app, messaging channels such as iMessage, and connected-service features. Intended for people aged 18 and older.
- Messaging identifier: your phone number or messaging ID is used to create and recognise your account, deliver replies, reminders and follow-ups, link a later web sign-in, and keep the service secure.
- Email is optional if you only use a messaging channel; web sign-in and purchases need one.
- Group chats: if you add Maverick to a group conversation, messages from other participants are processed so it can respond. Tell the group.
- Human review: a limited number of authorised employees and service providers may access conversations, files and task results for support, troubleshooting, safety, legal compliance and product improvement, with access restricted and logged. You may opt out of human review for product improvement by emailing contact@usemaverick.io; necessary support, security and legal reviews still apply.
- Google Workspace: Gmail, Calendar, Drive/Docs/Sheets/Slides, Meet and Forms actions run within permissions you grant, and can have external effects (sending, inviting, changing file access). Information returned by Google can become part of chat results, documents, task history and assistant memory.
- AI processing: relevant instructions, conversation context and connected-service information are sent through Cloudflare to AI processing services, including configured OpenAI model routes. Processing is not limited to your device.
- Training: the policy states chats, files and connected-app information are not used to train AI models, and model providers do not use this content to train their general-purpose models, subject to abuse-detection allowances and stricter Google restrictions.
- Deletion: the terms mention requesting deletion via contact@usemaverick.io. Exact deletion timelines and memory-erasure behaviour are NOT VERIFIED here; read the current policy sections on retention and rights before relying on them.

## Practical hygiene

1. Never send passwords, one-time codes, full card numbers or identity documents into the chat.
2. Connect apps one at a time, narrowest scope, read-only first; disconnect what you stop using.
3. Keep sensitive group topics out of chats Maverick sits in, and remove it when coordination ends.
4. Verify bookings and cancellations in the provider's own app or email, not only in the thread.
5. Screenshot or export approval confirmations for payments and cancellations.
6. Re-read the privacy policy and terms after major product changes; beta products change operators, pricing and data practices faster than mature ones — the operator-name discrepancy in [sources.md](sources.md) is a reminder.
7. If a prompt ever arrives for an action you did not request, decline it and ask Maverick to explain what triggered it before continuing.
