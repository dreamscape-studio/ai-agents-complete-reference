---
name: private-vs-shared-work
description: "Private Vs Shared Work skill."
---

# Lindy — Private vs shared work

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Some Lindy work belongs in a channel, some must stay 1:1. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Data sensitivity
- audience
- approval needs

## Workflow

1. Classify the task by audience before starting
2. Shared: team context, visible approvals, seat implications
3. Private: personal inbox, HR, finance, anything about an individual
4. Move misplaced work and delete the shared copy where possible

## Guardrail

When unsure, start private and publish the summary, not the raw work.

## Evidence of done

Classification note in the task brief. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Shared-channel convenience is how salary and health details leak.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.
## Worked example

Worked through one real-shaped case: a setup that has grown organically — several connected accounts, overlapping permissions, rules written at different times — and now needs one deliberate pass before more automation is layered on.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- Data sensitivity.
- Audience.
- Approval needs.

The instruction names the outcome ("Some Lindy work belongs in a channel, some must stay 1:1."), the ceiling (£75 where money applies), the decision point (within 48 hours) and the deadline (Monday).

Lindy works the reversible steps first — in this skill that includes: private: personal inbox, HR, finance, anything about an individual. It reports options and evidence before any committing step, not after.

Approval moment: When unsure, start private and publish the summary, not the raw work. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Classification note in the task brief. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Shared-channel convenience is how salary and health details leak. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Permission wider than the task.** A connection granted for reading can also send, delete or pay. Recovery: downgrade to read-only or the narrowest scope, re-test the workflow, and record the scope in a connection register.
- **Rule conflict nobody noticed.** Two standing rules contradict each other and the agent picks silently. Recovery: surface the conflict, decide which rule wins, rewrite both places, and date the change.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: classification note in the task brief.
- [ ] Approval gate respected: when unsure, start private and publish the summary, not the raw work. Confirm the approval you gave matches what was actually executed.
- [ ] A test action proves the narrowed scope still does the job — and cannot do more.
- [ ] Recovery and export paths were actually exercised, not just documented.
- [ ] The connection/permission register matches what the provider's own settings pages show.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Changes to who can approve, spend or see data are owner decisions, never agent defaults.
- Least privilege by default: read before write, one account at a time, revoke what is no longer used.
- Passwords, one-time codes and recovery keys never pass through chat; use the documented vault/SSO path.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

This skill rests on documented Lindy capabilities in [capabilities](../../capabilities.md): "Approval guardrails for writes/external actions in shared threads". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: HIPAA coverage requires Enterprise with a signed BAA; without that, health-data handling is NOT VERIFIED.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
