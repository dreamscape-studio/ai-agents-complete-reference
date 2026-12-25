---
name: audit-log-review
description: "Audit Log Review skill."
---

# Lindy — Audit log review

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Enterprise audit logs only help if someone reads them. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Log scope
- review cadence
- anomaly definitions

## Workflow

1. Confirm what the logs actually capture — NOT VERIFIED until inspected in your workspace
2. Review weekly for unusual writes, connections, approvals
3. Investigate anomalies before expanding access
4. Keep review notes with dates

## Guardrail

Logs you never read are not a control.

## Evidence of done

Review notes with anomalies and dispositions. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Audit logs are documented for Enterprise; confirm your plan includes them.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.
## Worked example

Concrete case: a setup that has grown organically — several connected accounts, overlapping permissions, rules written at different times — and now needs one deliberate pass before more automation is layered on.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- Log scope.
- Review cadence.
- Anomaly definitions.

You state the outcome in one sentence — "Enterprise audit logs only help if someone reads them." — plus the bounds: £250 ceiling where spend applies, decision before the end of the month, nothing committed after Thursday without a fresh yes.

Lindy works the reversible steps first — in this skill that includes: investigate anomalies before expanding access. It reports options and evidence before any committing step, not after.

Approval moment: Logs you never read are not a control. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Review notes with anomalies and dispositions. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Audit logs are documented for Enterprise; confirm your plan includes them. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Permission wider than the task.** A connection granted for reading can also send, delete or pay. Recovery: downgrade to read-only or the narrowest scope, re-test the workflow, and record the scope in a connection register.
- **Rule conflict nobody noticed.** Two standing rules contradict each other and the agent picks silently. Recovery: surface the conflict, decide which rule wins, rewrite both places, and date the change.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: review notes with anomalies and dispositions.
- [ ] Approval gate respected: logs you never read are not a control. Confirm the approval you gave matches what was actually executed.
- [ ] Recovery and export paths were actually exercised, not just documented.
- [ ] The connection/permission register matches what the provider's own settings pages show.
- [ ] A test action proves the narrowed scope still does the job — and cannot do more.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Passwords, one-time codes and recovery keys never pass through chat; use the documented vault/SSO path.
- Changes to who can approve, spend or see data are owner decisions, never agent defaults.
- Least privilege by default: read before write, one account at a time, revoke what is no longer used.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

This skill rests on documented Lindy capabilities in [capabilities](../../capabilities.md): "Enterprise controls: SSO/SCIM, audit logs, HIPAA with signed BAA, dedicated support/onboarding". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: HIPAA coverage requires Enterprise with a signed BAA; without that, health-data handling is NOT VERIFIED.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
