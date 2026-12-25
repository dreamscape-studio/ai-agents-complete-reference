---
name: drive-file-retrieval
description: "Drive File Retrieval skill."
---

# Lindy — Drive file retrieval

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

The right Drive file exists but nobody can find it. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Drive scope
- naming conventions
- sharing rules

## Workflow

1. Search by content and owner, not filename alone
2. Return links with last-modified dates
3. Flag near-duplicate versions
4. Never change sharing settings during retrieval

## Guardrail

Retrieval must not widen access; sharing changes need owner approval.

## Evidence of done

File links with version notes. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

The newest file is not always the approved one; check ownership and comments.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.
## Worked example

Worked through one real-shaped case: a messy export with duplicate rows, three date formats and a column nobody can define, which must become one trustworthy table before anyone charts it.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- Drive scope.
- Naming conventions.
- Sharing rules.

The instruction names the outcome ("The right Drive file exists but nobody can find it."), the ceiling (£75 where money applies), the decision point (by the end of the week) and the deadline (Tuesday).

Lindy works the reversible steps first — in this skill that includes: flag near-duplicate versions. It reports options and evidence before any committing step, not after.

Approval moment: Retrieval must not widen access; sharing changes need owner approval. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: File links with version notes. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** The newest file is not always the approved one; check ownership and comments. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Original overwritten.** The only copy of the source file is edited in place. Recovery: work on copies, keep the original read-only, and version every output with its transformation log.
- **Silent data loss during cleaning.** Deduplication or type conversion drops or mangles rows without a count. Recovery: demand row counts in and out plus a rejects file, restore from the untouched original, and re-run with every transformation logged.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: file links with version notes.
- [ ] Approval gate respected: retrieval must not widen access; sharing changes need owner approval. Confirm the approval you gave matches what was actually executed.
- [ ] Every transformation applied is listed and reversible from the original.
- [ ] Row/column counts reconcile between source, rejects and output.
- [ ] Spot-checked values match the source records exactly.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Personal or sensitive columns are minimised or masked before the data leaves your systems; identifiers the task does not need are removed first.
- Outputs are new files; source records are never edited or deleted by a cleaning/analysis task.
- Shared links to results carry the narrowest audience and an expiry where the platform allows.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: Lindy docs warn it can make mistakes, so unattended correctness of this workflow is NOT VERIFIED.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
