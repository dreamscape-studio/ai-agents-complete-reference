---
name: credit-card-purchase-gate
description: "Instinct skill: Credit-card purchase gate. A larger purchase would go on a connected credit card."
---

# Instinct skill: Credit-card purchase gate

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

A larger purchase would go on a connected credit card.

## Inputs to gather first

- Item and seller
- Total
- Warranty and returns
- Statement date and credit limit headroom

## Workflow

1. Require seller identity and return terms, not just price
2. Check the purchase against your monthly ceiling
3. Consider chargeback rights and keep the order confirmation
4. Approve with the total restated in your reply

## Approval gate

Your approval message should restate the amount; a bare 'yes' approves whatever was last mentioned.

## Evidence of done

Purchase confirmation with seller, total, and return terms on record

## Instinct-specific notes

Payment through Link or a credit card is documented for Instinct, and it checks before purchases. Whether any virtual-card or single-use-card mechanism is offered is NOT VERIFIED in the sources checked, so do not assume card details are shielded that way. Never paste a full card number, password, or one-time code into a chat.
## Worked example

Take a concrete case — a recurring charge that has crept up twice this year, a hard monthly ceiling it now threatens, and a decision needed before the next renewal date rather than after it.

You hand Instinct the brief in one message, supplying exactly the inputs this skill names:

- Item and seller.
- Total.
- Warranty and returns.
- Statement date and credit limit headroom.

The ask, stated plainly: "A larger purchase would go on a connected credit card." — with a ceiling of $90 where money is involved, a decision needed within 48 hours, and Monday as the hard deadline.

Instinct works the reversible steps first — in this skill that includes: consider chargeback rights and keep the order confirmation. It reports options and evidence before any committing step, not after.

Approval moment: Your approval message should restate the amount; a bare 'yes' approves whatever was last mentioned. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Purchase confirmation with seller, total, and return terms on record. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Paying the wrong amount or the wrong account.** A transposed digit or a look-alike payee sends money somewhere unrecoverable. Recovery: stop further payments, contact the bank/merchant the same day with timestamps and amounts, and require payee-plus-amount read-back on every future approval card.
- **Duplicate payment after a retry.** The first attempt actually succeeded but reported failure, and the retry pays twice. Recovery: check the bank/merchant ledger before any retry, dispute the duplicate with both references, and make 'verify before retry' a standing rule.
- **Renewal or price rise sails through unnoticed.** The watch task reported nothing because it checked the wrong date or the notice landed in spam. Recovery: anchor the watch to the contract's actual renewal date, confirm the notice channel, and decide cancel/renegotiate before the free-exit window closes.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: purchase confirmation with seller, total, and return terms on record.
- [ ] Approval gate respected: your approval message should restate the amount; a bare 'yes' approves whatever was last mentioned. Confirm the approval you gave matches what was actually executed.
- [ ] The charge on the bank/card statement matches the approved payee and total to the cent.
- [ ] Any subscription changed shows its new price, renewal date and exit terms in the provider's own account page.
- [ ] Receipts and references are filed outside the agent so the record survives losing access.
- [ ] Cost accounted: any amount charged through Link or your card, itemised against the ceiling you set, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- A monthly ceiling covers plan fees, credits/top-ups and purchases together; one skill's spend is not invisible to the others.
- Every payment shows exact payee, full total including fees/tax, date and cancellation terms on the approval step — never a rounded or partial figure.
- Full card numbers, one-time codes and recovery keys never enter the conversation; payment happens through the documented vault/card/Link path only.
- Instinct can pay through Link or a credit card and holds connected-account access; that payment path is the hard boundary of this skill — no charge, booking or message leaves without the approval named above.

## Documented capability grounding

This skill rests on documented Instinct capabilities in [capabilities](../../capabilities.md): "Pay through Link or a credit card". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Instinct: future pricing is unpublished, so the long-run cost of this delegation is NOT VERIFIED.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
