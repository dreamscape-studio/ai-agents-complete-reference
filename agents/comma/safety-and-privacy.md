# Comma — safety and privacy

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | **Safety and privacy** | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Comma or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## The trust boundary

Comma is a hosted or self-hosted open-source personal/work agent (agpl-3.0) organised around persistent tasks. Anything you connect — email, calendar, messages, payments, files, saved logins — becomes part of its working surface. Treat broad access as a decision with consequences, not a setup checkbox.

## Documented risks for Comma

- Hosted models, background tasks, cloud-computer runtime and storage consume credits; heavy use can exhaust a plan
- No credit rollover; no mid-month tier change for new Personal subscriptions
- Self-hosting shifts availability, upgrades, backups and security to you
- AGPL-3.0 obligations apply to modified/network use; open source is not a security certification
- Some integrations need provider app registration in your name
- Plan names/prices changed recently; older pages still show an $80 personal Pro tier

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
