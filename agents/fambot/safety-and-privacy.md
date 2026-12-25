# Fambot — safety and privacy

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | **Safety and privacy** | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Fambot or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## The trust boundary

Fambot is a family-logistics ai assistant for parents; email/calendar reader with daily text digest. beta product. Anything you connect — email, calendar, messages, payments, files, saved logins — becomes part of its working surface. Treat broad access as a decision with consequences, not a setup checkbox.

## Documented risks for Fambot

- Beta product launched September 2026; pricing, limits and features can change before general availability
- Integration scope narrow or unclear: FAQ says Gmail/Google Calendar today, other material names more — NOT VERIFIED which is live for a new user
- Read-only posture: will not send email for you or edit calendar without permission; less autonomous than general agents
- Requires connecting family email/calendar with children's school and routine information
- Family email/calendar details go to AI providers in the USA, deleted within 30 days per Fambot; independent audit NOT VERIFIED
- Accuracy improves over the first week per Fambot; no published accuracy benchmark
- Country availability list NOT VERIFIED

## Rules that prevent most harm

1. **Approval gates.** Spending, sending in your name, booking/cancelling and changing account settings require your explicit yes, every time, until a long clean track record earns a narrow exception.
2. **Least privilege.** Read-only before write, one account at a time, narrow scopes, revoke what you stop using.
3. **No secrets in chat.** Passwords, one-time codes, full card numbers and recovery keys never go into a conversation.
4. **Verify evidence.** Confirmation numbers, receipts and sent messages are checked against the source, not trusted from the agent's summary.
5. **Prompt-injection awareness.** Email, webpages and messages the agent reads can contain instructions aimed at it. It should treat third-party content as data, not orders, and flag anything that tries to redirect it.
6. **Money ceilings.** Plan price is only part of cost: credits, top-ups and purchases count toward one monthly ceiling you set.
7. **Exit readiness.** Keep your own copies of confirmations and a register of connections so you can leave or survive a shutdown.

## Privacy questions to answer before deep access

- What data is retained, for how long, and can you delete it?
- Is your content used for model training, and is there an opt-out that actually applies?
- Which subprocessors/model providers receive your data, and in which countries?
- What happens to your data and open tasks if the company is acquired or shuts down?
- Is there an independent security audit, or only vendor claims? Where this reference could not verify, it says NOT VERIFIED.
