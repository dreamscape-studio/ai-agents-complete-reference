---
name: hark-pro-hark-card-spend-controls
description: If invited to Hark Card, bound its use so agent purchases stay inside a pre-agreed envelope.
---

# Hark Card Spend Controls (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
If invited to Hark Card, bound its use so agent purchases stay inside a pre-agreed envelope.

## Hark surface
Hark Card (invited users, per Hark; general availability NOT VERIFIED). Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Confirm invitation status and current terms on official pages before relying on it
2. Set a per-purchase and monthly ceiling in standing rules, separate from plan cost
3. Require the merchant, amount and purpose in every approval request

## Approval gate
Every card transaction until a clean track record exists. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Transaction list reconciled against approvals given. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
Treating a digital card as play money; it spends real funds like any card. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.
## Worked example

Worked through one real-shaped case: a recurring charge that has crept up twice this year, a hard monthly ceiling it now threatens, and a decision needed before the next renewal date rather than after it.

You hand Hark Pro the brief in one message, supplying exactly the inputs this skill names:

- The goal in one sentence, with dates/times including timezone where relevant.
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling.
- Must-not list: merchants, people, substitutions or terms you will not accept.
- The stop point: where Hark pauses and waits for your explicit approval.

The ask, stated plainly: "If invited to Hark Card, bound its use so agent purchases stay inside a pre-agreed envelope." — with a ceiling of $60 where money is involved, a decision needed within 48 hours, and Tuesday as the hard deadline.

Hark Pro works the reversible steps first — in this skill that includes: set a per-purchase and monthly ceiling in standing rules, separate from plan cost. It reports options and evidence before any committing step, not after.

Approval moment: Every card transaction until a clean track record exists. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Transaction list reconciled against approvals given. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Treating a digital card as play money; it spends real funds like any card. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Paying the wrong amount or the wrong account.** A transposed digit or a look-alike payee sends money somewhere unrecoverable. Recovery: stop further payments, contact the bank/merchant the same day with timestamps and amounts, and require payee-plus-amount read-back on every future approval card.
- **Duplicate payment after a retry.** The first attempt actually succeeded but reported failure, and the retry pays twice. Recovery: check the bank/merchant ledger before any retry, dispute the duplicate with both references, and make 'verify before retry' a standing rule.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: transaction list reconciled against approvals given.
- [ ] Approval gate respected: every card transaction until a clean track record exists. Confirm the approval you gave matches what was actually executed.
- [ ] Receipts and references are filed outside the agent so the record survives losing access.
- [ ] The charge on the bank/card statement matches the approved payee and total to the cent.
- [ ] Any subscription changed shows its new price, renewal date and exit terms in the provider's own account page.
- [ ] Cost accounted: usage counted against your plan's limits (described only as multiples, not concrete quotas), compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Full card numbers, one-time codes and recovery keys never enter the conversation; payment happens through the documented vault/card/Link path only.
- A monthly ceiling covers plan fees, credits/top-ups and purchases together; one skill's spend is not invisible to the others.
- Every payment shows exact payee, full total including fees/tax, date and cancellation terms on the approval step — never a rounded or partial figure.
- Hark works in its cloud, not solely on your device: anything this skill touches (credentials in the vault, Hark Card spend, connected email/calendar) sits inside that trust boundary, so keep scopes narrow and revoke connections you stop using.

## Documented capability grounding

This skill rests on documented Hark Pro capabilities in [capabilities](../../capabilities.md): "Hark Card digital payment card for invited users, according to Hark". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Hark Pro: usage limits are described only as multiples, not concrete quotas, so exact headroom for a long run is NOT VERIFIED.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
