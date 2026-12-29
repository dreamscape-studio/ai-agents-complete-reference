# OpenClaw — safety and privacy

[All agents](../README.md) | [Repository home](../../README.md)

[Overview](README.md) | [Capabilities](capabilities.md) | [Channels and integrations](channels-and-integrations.md) | [Pricing and limits](pricing-and-limits.md) | [Getting started](getting-started.md) | [Prompts](prompts.md) | [Templates](templates.md) | [Checklists](checklists.md) | **Safety and privacy** | [Sources](sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with OpenClaw or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## The trust boundary

OpenClaw is a open-source, self-hosted personal-agent platform (mit). Anything you connect — email, calendar, messages, payments, files, saved logins — becomes part of its working surface. Treat broad access as a decision with consequences, not a setup checkbox.

## Documented risks for OpenClaw

- You own installation, updates, configuration, backups and security hardening
- Broad host/account access means mistakes or compromise can affect files, credentials, messages and connected services
- Prompt injection through email, webpages and messages is a documented risk
- Third-party skills are executable supply-chain risk and have included malicious submissions per security reporting
- Exposing the Gateway beyond a trusted network without strong authentication is dangerous
- One Gateway/agent is not a strong security boundary between mutually untrusted users
- Rapid development can change commands, configuration and behaviour between releases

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

## Network exposure

Local or self-hosted does not mean unreachable: keep any local API bound to localhost unless you deliberately put it behind authentication and a proxy, treat API keys and model-provider keys as secrets that never go into prompts or shared configs, and assume content the tool reads (web pages, files, tool output) can carry prompt injection aimed at the model.
