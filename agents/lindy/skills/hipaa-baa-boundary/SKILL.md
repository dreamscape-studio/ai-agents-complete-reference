---
name: hipaa-baa-boundary
description: "Hipaa Baa Boundary skill."
---

# Lindy — HIPAA/BAA boundary

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Health-adjacent work must stay inside the signed boundary. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Plan tier
- signed BAA status
- data types involved

## Workflow

1. Confirm Enterprise plan and signed BAA before any PHI touches Lindy
2. Keep PHI out of shared Slack channels regardless
3. Document which workflows are in-scope
4. Train the team on the boundary

## Guardrail

HIPAA support requires Enterprise with a signed BAA (documented); without both, no PHI.

## Evidence of done

Boundary memo with plan/BAA evidence. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

A BAA for one product does not cover every connected tool in the chain.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.
## Worked example

Worked through one real-shaped case: a routine appointment cycle: one booking to move, one refill or check-up falling due inside the same fortnight, and a hard constraint that nothing clinical is decided by the agent.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- Plan tier.
- Signed BAA status.
- Data types involved.

You state the outcome in one sentence — "Health-adjacent work must stay inside the signed boundary." — plus the bounds: $150 ceiling where spend applies, decision within 48 hours, nothing committed after Monday without a fresh yes.

Lindy works the reversible steps first — in this skill that includes: document which workflows are in-scope. It reports options and evidence before any committing step, not after.

Approval moment: HIPAA support requires Enterprise with a signed BAA (documented); without both, no PHI. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Boundary memo with plan/BAA evidence. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** A BAA for one product does not cover every connected tool in the chain. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Wrong-patient or wrong-record match.** Similar names or a shared family account make the agent act on the wrong record. Recovery: stop, confirm the exact person and record in the source system yourself, and re-run only the administrative step — never let a corrected guess carry clinical details with it.
- **Administrative drift into advice.** A scheduling or refill task slides into interpreting symptoms, results or dosage. Recovery: cut the task back to dates, bookings and paperwork, and route every clinical question to the clinician or pharmacist directly.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: boundary memo with plan/BAA evidence.
- [ ] Approval gate respected: HIPAA support requires Enterprise with a signed BAA (documented); without both, no PHI. Confirm the approval you gave matches what was actually executed.
- [ ] Reminders are addressed to a private channel you control.
- [ ] The appointment/refill exists in the provider's own system under the correct person, date and time — not only in the agent's summary.
- [ ] No clinical content was generated, altered or forwarded beyond what you supplied.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Where a signed BAA or equivalent health-data agreement is required and absent, treat health-data handling as NOT VERIFIED and keep identifiable details out.
- Administrative only: bookings, reminders, refills paperwork and record retrieval — never diagnosis, triage, dosage or interpretation of results.
- Health details stay in the narrowest channel available; nothing clinical goes into shared threads, group chats or broadly connected tools.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

This skill rests on documented Lindy capabilities in [capabilities](../../capabilities.md): "Enterprise controls: SSO/SCIM, audit logs, HIPAA with signed BAA, dedicated support/onboarding". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: Lindy docs warn it can make mistakes, so unattended correctness of this workflow is NOT VERIFIED.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
