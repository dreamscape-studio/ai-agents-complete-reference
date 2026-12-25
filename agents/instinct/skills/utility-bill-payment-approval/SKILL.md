---
name: utility-bill-payment-approval
description: "Instinct skill: Utility bill payment after approval. A utility bill is due and you want it sorted without logging into the provider."
---

# Instinct skill: Utility bill payment after approval

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

A utility bill is due and you want it sorted without logging into the provider.

## Inputs to gather first

- Provider
- Account reference last digits
- Amount expected
- Due date
- Payment method on file

## Workflow

1. Ask Instinct to present the bill: payee, amount, period, due date, and how it compares with last month
2. Investigate any jump before paying
3. Approve the exact amount
4. Require the payment confirmation and match it to your statement later

## Approval gate

Approval is per bill and per amount; last month's approval does not authorise this month's different figure.

## Evidence of done

Paid bill with confirmation reference and amount matched to your statement

## Instinct-specific notes

Sorting out and paying bills after your approval is a documented Instinct capability, with payment through Link or a credit card. The approval is the product: never convert it into a standing blank cheque. Require the payee, account reference (last digits only), amount, due date, and a payment confirmation you can match to your own statement.
## Worked example

Concrete case: a recurring charge that has crept up twice this year, a hard monthly ceiling it now threatens, and a decision needed before the next renewal date rather than after it.

You hand Instinct the brief in one message, supplying exactly the inputs this skill names:

- Provider.
- Account reference last digits.
- Amount expected.
- Due date.
- Payment method on file.

The instruction names the outcome ("A utility bill is due and you want it sorted without logging into the provider."), the ceiling (£120 where money applies), the decision point (within 48 hours) and the deadline (Tuesday).

Instinct works the reversible steps first — in this skill that includes: approve the exact amount. It reports options and evidence before any committing step, not after.

Approval moment: Approval is per bill and per amount; last month's approval does not authorise this month's different figure. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Paid bill with confirmation reference and amount matched to your statement. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Duplicate payment after a retry.** The first attempt actually succeeded but reported failure, and the retry pays twice. Recovery: check the bank/merchant ledger before any retry, dispute the duplicate with both references, and make 'verify before retry' a standing rule.
- **Renewal or price rise sails through unnoticed.** The watch task reported nothing because it checked the wrong date or the notice landed in spam. Recovery: anchor the watch to the contract's actual renewal date, confirm the notice channel, and decide cancel/renegotiate before the free-exit window closes.
- **Paying the wrong amount or the wrong account.** A transposed digit or a look-alike payee sends money somewhere unrecoverable. Recovery: stop further payments, contact the bank/merchant the same day with timestamps and amounts, and require payee-plus-amount read-back on every future approval card.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: paid bill with confirmation reference and amount matched to your statement.
- [ ] Approval gate respected: approval is per bill and per amount; last month's approval does not authorise this month's different figure. Confirm the approval you gave matches what was actually executed.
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

This skill rests on documented Instinct capabilities in [capabilities](../../capabilities.md): "Sort out and pay bills after your approval". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Instinct: exact current official wording on model-training use/opt-out was NOT VERIFIED in the pages checked.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
