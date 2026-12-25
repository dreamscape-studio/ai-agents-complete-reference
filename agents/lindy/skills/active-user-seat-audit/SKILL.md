---
name: active-user-seat-audit
description: "Active User Seat Audit skill."
---

# Lindy — Active-user seat audit

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Anyone using Lindy in Slack takes a paid seat. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Workspace member list
- who actually used Lindy this month

## Workflow

1. List active users from Billing/admin
2. Match against people who still need access
3. Remove or restrict dormant users per admin controls
4. Re-audit after every team change

## Guardrail

Seat cost grows per active user; casual channel exposure is a billing decision.

## Evidence of done

Seat list with keep/remove decisions and dates. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

A viral internal demo can create seats faster than value; stage the rollout.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.
## Worked example

Concrete case: a recurring charge that has crept up twice this year, a hard monthly ceiling it now threatens, and a decision needed before the next renewal date rather than after it.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- Workspace member list.
- Who actually used Lindy this month.

The ask, stated plainly: "Anyone using Lindy in Slack takes a paid seat." — with a ceiling of $150 where money is involved, a decision needed within 48 hours, and Thursday as the hard deadline.

Lindy works the reversible steps first — in this skill that includes: remove or restrict dormant users per admin controls. It reports options and evidence before any committing step, not after.

Approval moment: Seat cost grows per active user; casual channel exposure is a billing decision. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Seat list with keep/remove decisions and dates. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** A viral internal demo can create seats faster than value; stage the rollout. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Renewal or price rise sails through unnoticed.** The watch task reported nothing because it checked the wrong date or the notice landed in spam. Recovery: anchor the watch to the contract's actual renewal date, confirm the notice channel, and decide cancel/renegotiate before the free-exit window closes.
- **Paying the wrong amount or the wrong account.** A transposed digit or a look-alike payee sends money somewhere unrecoverable. Recovery: stop further payments, contact the bank/merchant the same day with timestamps and amounts, and require payee-plus-amount read-back on every future approval card.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: seat list with keep/remove decisions and dates.
- [ ] Approval gate respected: seat cost grows per active user; casual channel exposure is a billing decision. Confirm the approval you gave matches what was actually executed.
- [ ] Any subscription changed shows its new price, renewal date and exit terms in the provider's own account page.
- [ ] Receipts and references are filed outside the agent so the record survives losing access.
- [ ] The charge on the bank/card statement matches the approved payee and total to the cent.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Every payment shows exact payee, full total including fees/tax, date and cancellation terms on the approval step — never a rounded or partial figure.
- Full card numbers, one-time codes and recovery keys never enter the conversation; payment happens through the documented vault/card/Link path only.
- A monthly ceiling covers plan fees, credits/top-ups and purchases together; one skill's spend is not invisible to the others.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: official pricing pages conflicted on entry price/credits on the check date, so exact credit cost is NOT VERIFIED until checked in workspace Billing.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
