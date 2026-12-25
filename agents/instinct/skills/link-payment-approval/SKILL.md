---
name: link-payment-approval
description: "Instinct skill: Approving a Link payment. A purchase is ready and payment would go through Link."
---

# Instinct skill: Approving a Link payment

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

A purchase is ready and payment would go through Link.

## Inputs to gather first

- Merchant
- Item
- Total including fees and delivery
- Return terms

## Workflow

1. Read the approval request as a contract: merchant, item, total
2. Check the total against the option you approved earlier
3. Confirm delivery address and return window
4. Approve or decline explicitly, then keep the receipt outside the chat

## Approval gate

If the total moved since the quote, the approval resets; ask why before approving the new figure.

## Evidence of done

Approved payment with receipt, or a declined request with the reason recorded

## Instinct-specific notes

Payment through Link or a credit card is documented for Instinct, and it checks before purchases. Whether any virtual-card or single-use-card mechanism is offered is NOT VERIFIED in the sources checked, so do not assume card details are shielded that way. Never paste a full card number, password, or one-time code into a chat.
## Worked example

Concrete case: a recurring charge that has crept up twice this year, a hard monthly ceiling it now threatens, and a decision needed before the next renewal date rather than after it.

You hand Instinct the brief in one message, supplying exactly the inputs this skill names:

- Merchant.
- Item.
- Total including fees and delivery.
- Return terms.

You state the outcome in one sentence — "A purchase is ready and payment would go through Link." — plus the bounds: £40 ceiling where spend applies, decision inside ten days, nothing committed after Saturday without a fresh yes.

Instinct works the reversible steps first — in this skill that includes: confirm delivery address and return window. It reports options and evidence before any committing step, not after.

Approval moment: If the total moved since the quote, the approval resets; ask why before approving the new figure. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Approved payment with receipt, or a declined request with the reason recorded. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Renewal or price rise sails through unnoticed.** The watch task reported nothing because it checked the wrong date or the notice landed in spam. Recovery: anchor the watch to the contract's actual renewal date, confirm the notice channel, and decide cancel/renegotiate before the free-exit window closes.
- **Paying the wrong amount or the wrong account.** A transposed digit or a look-alike payee sends money somewhere unrecoverable. Recovery: stop further payments, contact the bank/merchant the same day with timestamps and amounts, and require payee-plus-amount read-back on every future approval card.
- **Duplicate payment after a retry.** The first attempt actually succeeded but reported failure, and the retry pays twice. Recovery: check the bank/merchant ledger before any retry, dispute the duplicate with both references, and make 'verify before retry' a standing rule.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: approved payment with receipt, or a declined request with the reason recorded.
- [ ] Approval gate respected: if the total moved since the quote, the approval resets; ask why before approving the new figure. Confirm the approval you gave matches what was actually executed.
- [ ] The charge on the bank/card statement matches the approved payee and total to the cent.
- [ ] Any subscription changed shows its new price, renewal date and exit terms in the provider's own account page.
- [ ] Receipts and references are filed outside the agent so the record survives losing access.
- [ ] Cost accounted: any amount charged through Link or your card, itemised against the ceiling you set, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Every payment shows exact payee, full total including fees/tax, date and cancellation terms on the approval step — never a rounded or partial figure.
- Full card numbers, one-time codes and recovery keys never enter the conversation; payment happens through the documented vault/card/Link path only.
- A monthly ceiling covers plan fees, credits/top-ups and purchases together; one skill's spend is not invisible to the others.
- Instinct can pay through Link or a credit card and holds connected-account access; that payment path is the hard boundary of this skill — no charge, booking or message leaves without the approval named above.

## Documented capability grounding

This skill rests on documented Instinct capabilities in [capabilities](../../capabilities.md): "Pay through Link or a credit card". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Instinct: exact current official wording on model-training use/opt-out was NOT VERIFIED in the pages checked.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
