---
name: workspace-memory-curation
description: "Workspace Memory Curation skill."
---

# Lindy — Workspace memory curation

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Persistent memory accumulates stale preferences. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Memory scope
- who may edit
- review cadence

## Workflow

1. List what is remembered, grouped by person/project
2. Date each item and note its source
3. Delete superseded preferences, do not stack contradictions
4. Re-confirm high-impact items quarterly

## Guardrail

Memory about a person is shared context in a team workspace; keep private notes out.

## Evidence of done

Curated memory list with deletions confirmed. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Stale memory causes confident wrong actions; freshness beats completeness.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.
## Worked example

Take a concrete case — a setup that has grown organically — several connected accounts, overlapping permissions, rules written at different times — and now needs one deliberate pass before more automation is layered on.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- Memory scope.
- Who may edit.
- Review cadence.

The ask, stated plainly: "Persistent memory accumulates stale preferences." — with a ceiling of $90 where money is involved, a decision needed before the end of the month, and Friday as the hard deadline.

Lindy works the reversible steps first — in this skill that includes: delete superseded preferences, do not stack contradictions. It reports options and evidence before any committing step, not after.

Approval moment: Memory about a person is shared context in a team workspace; keep private notes out. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Curated memory list with deletions confirmed. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Stale memory causes confident wrong actions; freshness beats completeness. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Rule conflict nobody noticed.** Two standing rules contradict each other and the agent picks silently. Recovery: surface the conflict, decide which rule wins, rewrite both places, and date the change.
- **Lock-out or orphaned access.** The only admin, key or recovery path belongs to a departed person or a dead account. Recovery: restore owner-held recovery first, rotate exposed credentials, and keep an exit/export copy you control.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: curated memory list with deletions confirmed.
- [ ] Approval gate respected: memory about a person is shared context in a team workspace; keep private notes out. Confirm the approval you gave matches what was actually executed.
- [ ] Recovery and export paths were actually exercised, not just documented.
- [ ] The connection/permission register matches what the provider's own settings pages show.
- [ ] A test action proves the narrowed scope still does the job — and cannot do more.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Least privilege by default: read before write, one account at a time, revoke what is no longer used.
- Passwords, one-time codes and recovery keys never pass through chat; use the documented vault/SSO path.
- Changes to who can approve, spend or see data are owner decisions, never agent defaults.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

This skill rests on documented Lindy capabilities in [capabilities](../../capabilities.md): "Scheduled routines, daily briefs/nudges and persistent workspace memory/context". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: Lindy docs warn it can make mistakes, so unattended correctness of this workflow is NOT VERIFIED.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
