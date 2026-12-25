---
name: shared-channel-approval-gates
description: "Shared Channel Approval Gates skill."
---

# Lindy — Shared-channel approval gates

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Lindy will write to CRM/email from a thread several people can trigger. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- List of write actions
- approver per action
- expiry for pending approvals

## Workflow

1. Enumerate every external write the skill can trigger
2. Route each write to a named approver in-thread
3. Expire stale approvals instead of executing them late
4. Log who approved what and when

## Guardrail

A reaction or silence is not approval; require an explicit yes from the named approver.

## Evidence of done

Approval log with action, approver, timestamp, and resulting record link. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Guardrails are configuration, not default behaviour — test with a harmless write first.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.
## Worked example

Worked through one real-shaped case: a setup that has grown organically — several connected accounts, overlapping permissions, rules written at different times — and now needs one deliberate pass before more automation is layered on.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- List of write actions.
- Approver per action.
- Expiry for pending approvals.

The ask, stated plainly: "Lindy will write to CRM/email from a thread several people can trigger." — with a ceiling of £75 where money is involved, a decision needed by the end of the week, and Tuesday as the hard deadline.

Lindy works the reversible steps first — in this skill that includes: expire stale approvals instead of executing them late. It reports options and evidence before any committing step, not after.

Approval moment: A reaction or silence is not approval; require an explicit yes from the named approver. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Approval log with action, approver, timestamp, and resulting record link. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Guardrails are configuration, not default behaviour — test with a harmless write first. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Lock-out or orphaned access.** The only admin, key or recovery path belongs to a departed person or a dead account. Recovery: restore owner-held recovery first, rotate exposed credentials, and keep an exit/export copy you control.
- **Permission wider than the task.** A connection granted for reading can also send, delete or pay. Recovery: downgrade to read-only or the narrowest scope, re-test the workflow, and record the scope in a connection register.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: approval log with action, approver, timestamp, and resulting record link.
- [ ] Approval gate respected: A reaction or silence is not approval; require an explicit yes from the named approver. Confirm the approval you gave matches what was actually executed.
- [ ] A test action proves the narrowed scope still does the job — and cannot do more.
- [ ] Recovery and export paths were actually exercised, not just documented.
- [ ] The connection/permission register matches what the provider's own settings pages show.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Least privilege by default: read before write, one account at a time, revoke what is no longer used.
- Passwords, one-time codes and recovery keys never pass through chat; use the documented vault/SSO path.
- Changes to who can approve, spend or see data are owner decisions, never agent defaults.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

This skill rests on documented Lindy capabilities in [capabilities](../../capabilities.md): "Approval guardrails for writes/external actions in shared threads". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: Lindy docs warn it can make mistakes, so unattended correctness of this workflow is NOT VERIFIED.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
