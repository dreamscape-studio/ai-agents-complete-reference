---
name: duplicate-charge-review
description: "Instinct skill: Duplicate-charge review. Your statement shows what looks like the same charge twice."
---

# Instinct skill: Duplicate-charge review

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

Your statement shows what looks like the same charge twice.

## Inputs to gather first

- Statement lines
- Order confirmations
- Amounts and dates
- Merchant names as shown

## Workflow

1. Match each charge to a confirmation
2. Distinguish authorisation holds from settled charges
3. Ask the merchant first with evidence
4. Dispute with the issuer only for the duplicate, with the timeline attached

## Approval gate

Holds that fall off are not duplicates; disputing a legitimate charge can freeze the wrong thing.

## Evidence of done

Each charge explained, or a dispute filed for the true duplicate

## Instinct-specific notes

Sorting out and paying bills after your approval is a documented Instinct capability, with payment through Link or a credit card. The approval is the product: never convert it into a standing blank cheque. Require the payee, account reference (last digits only), amount, due date, and a payment confirmation you can match to your own statement.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
