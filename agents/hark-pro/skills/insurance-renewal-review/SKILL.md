---
name: hark-pro-insurance-renewal-review
description: Review insurance renewals with Hark research while declarations remain yours alone.
---

# Insurance Renewal Review (Hark Pro skill)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Hark Pro or its maker. Vendor claims are documented claims, not independent proof. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date. Confirm prices and availability on official pages before paying.

## Purpose
Review insurance renewals with Hark research while declarations remain yours alone.

## Hark surface
Handoff research. Grounding: see [capabilities](../../capabilities.md), [channels and integrations](../../channels-and-integrations.md) and [pricing and limits](../../pricing-and-limits.md). Anything beyond those documented surfaces is NOT VERIFIED.

## Inputs to prepare
- The goal in one sentence, with dates/times including timezone where relevant
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling
- Must-not list: merchants, people, substitutions or terms you will not accept
- The stop point: where Hark pauses and waits for your explicit approval

## Workflow
1. Gather current cover, excess, exclusions and renewal price
2. Compare like-for-like cover, not just premium
3. Declarations about health, claims or property are answered by you personally

## Approval gate
Buying, cancelling or answering declaration questions. Approval is given on an approval card showing exact action, recipient/merchant, full total, timing and cancellation/refund terms — never on a vague summary.

## Evidence of done
Comparison with cover differences highlighted. Verify evidence against the source (merchant, bank, calendar, source app), not against Hark's summary alone.

## Failure mode to watch
A cheaper policy that quietly drops the cover you need. If it happens: stop the task, preserve timestamps/amounts, undo harm directly with the merchant or recipient, write an incident note, and change the standing rule before retrying.
## Worked example

Worked through one real-shaped case: a recurring charge that has crept up twice this year, a hard monthly ceiling it now threatens, and a decision needed before the next renewal date rather than after it.

You hand Hark Pro the brief in one message, supplying exactly the inputs this skill names:

- The goal in one sentence, with dates/times including timezone where relevant.
- Budget ceiling including fees, tax and delivery, and how it counts toward your monthly ceiling.
- Must-not list: merchants, people, substitutions or terms you will not accept.
- The stop point: where Hark pauses and waits for your explicit approval.

The instruction names the outcome ("Review insurance renewals with Hark research while declarations remain yours alone."), the ceiling ($150 where money applies), the decision point (within 48 hours) and the deadline (Thursday).

Hark Pro works the reversible steps first — in this skill that includes: compare like-for-like cover, not just premium. It reports options and evidence before any committing step, not after.

Approval moment: Buying, cancelling or answering declaration questions. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Comparison with cover differences highlighted. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** A cheaper policy that quietly drops the cover you need. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Duplicate payment after a retry.** The first attempt actually succeeded but reported failure, and the retry pays twice. Recovery: check the bank/merchant ledger before any retry, dispute the duplicate with both references, and make 'verify before retry' a standing rule.
- **Renewal or price rise sails through unnoticed.** The watch task reported nothing because it checked the wrong date or the notice landed in spam. Recovery: anchor the watch to the contract's actual renewal date, confirm the notice channel, and decide cancel/renegotiate before the free-exit window closes.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: comparison with cover differences highlighted.
- [ ] Approval gate respected: buying, cancelling or answering declaration questions. Confirm the approval you gave matches what was actually executed.
- [ ] Receipts and references are filed outside the agent so the record survives losing access.
- [ ] The charge on the bank/card statement matches the approved payee and total to the cent.
- [ ] Any subscription changed shows its new price, renewal date and exit terms in the provider's own account page.
- [ ] Cost accounted: usage counted against your plan's limits (described only as multiples, not concrete quotas), compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Every payment shows exact payee, full total including fees/tax, date and cancellation terms on the approval step — never a rounded or partial figure.
- Full card numbers, one-time codes and recovery keys never enter the conversation; payment happens through the documented vault/card/Link path only.
- A monthly ceiling covers plan fees, credits/top-ups and purchases together; one skill's spend is not invisible to the others.
- Hark works in its cloud, not solely on your device: anything this skill touches (credentials in the vault, Hark Card spend, connected email/calendar) sits inside that trust boundary, so keep scopes narrow and revoke connections you stop using.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Handoff research. Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Hark Pro: usage limits are described only as multiples, not concrete quotas, so exact headroom for a long run is NOT VERIFIED.

## Related
- [All Hark Pro skills](../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
