# Ohai — safety and privacy

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | **Safety and privacy** | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Ohai or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## The trust boundary

Ohai is a household/family ai assistant; shared-calendar and task-coordination app. Anything you connect — email, calendar, messages, payments, files, saved logins — becomes part of its working surface. Treat broad access as a decision with consequences, not a setup checkbox.

## Documented risks for Ohai

- Shared household calendars and family task coordination are Premium features
- Pricing scales by number of people; no published annual discount found
- Exact free-tier limits and trial length unpublished on fetched pages
- Independent security audit NOT VERIFIED
- Booking appointments, paying bills or other external transactions NOT VERIFIED as current capabilities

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
