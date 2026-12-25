---
name: exit-and-export-drill
description: "Exit And Export Drill skill."
---

# Lindy — Exit and export drill

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Leaving Lindy, or surviving its shutdown, needs rehearsal. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Connection register
- open tasks
- routines
- confirmations archive

## Workflow

1. Export/list open tasks, routines, and confirmations
2. Revoke one test integration to prove the path
3. Confirm cancellation and renewal state in Billing
4. Keep records outside Lindy as you go

## Guardrail

Exit readiness is built during use, not during a crisis.

## Evidence of done

Drill report with timings and gaps. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Memory and routines may not export cleanly — NOT VERIFIED; keep your own copies.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.
## Worked example

Take a concrete case — a setup that has grown organically — several connected accounts, overlapping permissions, rules written at different times — and now needs one deliberate pass before more automation is layered on.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- Connection register.
- Open tasks.
- Routines.
- Confirmations archive.

The ask, stated plainly: "Leaving Lindy, or surviving its shutdown, needs rehearsal." — with a ceiling of £75 where money is involved, a decision needed before the end of the month, and Saturday as the hard deadline.

Lindy works the reversible steps first — in this skill that includes: confirm cancellation and renewal state in Billing. It reports options and evidence before any committing step, not after.

Approval moment: Exit readiness is built during use, not during a crisis. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Drill report with timings and gaps. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Memory and routines may not export cleanly — NOT VERIFIED; keep your own copies. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Lock-out or orphaned access.** The only admin, key or recovery path belongs to a departed person or a dead account. Recovery: restore owner-held recovery first, rotate exposed credentials, and keep an exit/export copy you control.
- **Permission wider than the task.** A connection granted for reading can also send, delete or pay. Recovery: downgrade to read-only or the narrowest scope, re-test the workflow, and record the scope in a connection register.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: drill report with timings and gaps.
- [ ] Approval gate respected: exit readiness is built during use, not during a crisis. Confirm the approval you gave matches what was actually executed.
- [ ] A test action proves the narrowed scope still does the job — and cannot do more.
- [ ] Recovery and export paths were actually exercised, not just documented.
- [ ] The connection/permission register matches what the provider's own settings pages show.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Passwords, one-time codes and recovery keys never pass through chat; use the documented vault/SSO path.
- Changes to who can approve, spend or see data are owner decisions, never agent defaults.
- Least privilege by default: read before write, one account at a time, revoke what is no longer used.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: Lindy docs warn it can make mistakes, so unattended correctness of this workflow is NOT VERIFIED.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
