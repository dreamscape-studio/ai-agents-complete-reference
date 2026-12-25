---
name: subscription-renewal-review
description: "Instinct skill: Subscription renewal review. Renewals quietly convert free trials and old subscriptions into charges."
---

# Instinct skill: Subscription renewal review

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

Renewals quietly convert free trials and old subscriptions into charges.

## Inputs to gather first

- Subscriptions you know of
- Renewal dates
- Keep/cancel criteria
- Monthly ceiling

## Workflow

1. List renewals in the next 60 days from email and statements you provide
2. Flag price rises since last term
3. Decide keep or cancel per item
4. Execute cancellations one at a time with confirmation evidence

## Approval gate

Cancelling through the agent still needs the provider's own confirmation; 'cancelled' without evidence is an open item.

## Evidence of done

Renewal calendar with keep/cancel decisions and cancellation confirmations

## Instinct-specific notes

Sorting out and paying bills after your approval is a documented Instinct capability, with payment through Link or a credit card. The approval is the product: never convert it into a standing blank cheque. Require the payee, account reference (last digits only), amount, due date, and a payment confirmation you can match to your own statement.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
