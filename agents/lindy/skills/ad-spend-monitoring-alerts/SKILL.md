---
name: ad-spend-monitoring-alerts
description: "Ad Spend Monitoring Alerts skill."
---

# Lindy — Ad-spend monitoring alerts

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Ad spend drifts over budget between manual checks. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Accounts to read
- daily caps
- alert threshold
- who can pause campaigns

## Workflow

1. Read spend on a routine
2. Alert only past the threshold with amount and pace
3. Recommend, do not execute, budget changes
4. Summarise weekly with cost per result if data exists

## Guardrail

Pausing or raising budgets is a spend decision needing human approval.

## Evidence of done

Alert log with spend figures and the human decision taken. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Platform attribution lags; state the data timestamp in every alert.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.
## Worked example

Worked through one real-shaped case: a recurring charge that has crept up twice this year, a hard monthly ceiling it now threatens, and a decision needed before the next renewal date rather than after it.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- Accounts to read.
- Daily caps.
- Alert threshold.
- Who can pause campaigns.

The ask, stated plainly: "Ad spend drifts over budget between manual checks." — with a ceiling of £180 where money is involved, a decision needed by the end of the week, and Tuesday as the hard deadline.

Lindy works the reversible steps first — in this skill that includes: recommend, do not execute, budget changes. It reports options and evidence before any committing step, not after.

Approval moment: Pausing or raising budgets is a spend decision needing human approval. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Alert log with spend figures and the human decision taken. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Platform attribution lags; state the data timestamp in every alert. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Paying the wrong amount or the wrong account.** A transposed digit or a look-alike payee sends money somewhere unrecoverable. Recovery: stop further payments, contact the bank/merchant the same day with timestamps and amounts, and require payee-plus-amount read-back on every future approval card.
- **Duplicate payment after a retry.** The first attempt actually succeeded but reported failure, and the retry pays twice. Recovery: check the bank/merchant ledger before any retry, dispute the duplicate with both references, and make 'verify before retry' a standing rule.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: alert log with spend figures and the human decision taken.
- [ ] Approval gate respected: pausing or raising budgets is a spend decision needing human approval. Confirm the approval you gave matches what was actually executed.
- [ ] Any subscription changed shows its new price, renewal date and exit terms in the provider's own account page.
- [ ] Receipts and references are filed outside the agent so the record survives losing access.
- [ ] The charge on the bank/card statement matches the approved payee and total to the cent.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- A monthly ceiling covers plan fees, credits/top-ups and purchases together; one skill's spend is not invisible to the others.
- Every payment shows exact payee, full total including fees/tax, date and cancellation terms on the approval step — never a rounded or partial figure.
- Full card numbers, one-time codes and recovery keys never enter the conversation; payment happens through the documented vault/card/Link path only.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

This skill rests on documented Lindy capabilities in [capabilities](../../capabilities.md): "CRM updates, lead response/prospecting, client reports, invoice chasing, review requests, ad-spend monitoring, competitor tracking, social-post drafting". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: Lindy docs warn it can make mistakes, so unattended correctness of this workflow is NOT VERIFIED.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
