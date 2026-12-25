---
name: document-summary-to-action
description: "Document Summary To Action skill."
---

# Lindy — Document summary to action

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

A long document must become decisions and tasks. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Document
- audience
- decision needed
- deadline

## Workflow

1. Summarise claims with page/section references
2. Extract commitments, dates, and owners
3. List contradictions and missing information
4. Propose actions separately from the summary

## Guardrail

Summaries of contracts are not legal advice; flag clauses for human review.

## Evidence of done

Summary with references and action list. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Fluent summaries hide uncertainty; mark inferred vs stated.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.
## Worked example

Concrete case: a messy export with duplicate rows, three date formats and a column nobody can define, which must become one trustworthy table before anyone charts it.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- Document.
- Audience.
- Decision needed.
- Deadline.

The instruction names the outcome ("A long document must become decisions and tasks."), the ceiling ($150 where money applies), the decision point (inside ten days) and the deadline (Friday).

Lindy works the reversible steps first — in this skill that includes: list contradictions and missing information. It reports options and evidence before any committing step, not after.

Approval moment: Summaries of contracts are not legal advice; flag clauses for human review. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Summary with references and action list. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Fluent summaries hide uncertainty; mark inferred vs stated. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Chart that misleads by design.** A truncated axis, cherry-picked window or wrong aggregation flatters the story. Recovery: re-plot from the cleaned table with full axes and stated windows, and check totals against the source.
- **Original overwritten.** The only copy of the source file is edited in place. Recovery: work on copies, keep the original read-only, and version every output with its transformation log.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: summary with references and action list.
- [ ] Approval gate respected: summaries of contracts are not legal advice; flag clauses for human review. Confirm the approval you gave matches what was actually executed.
- [ ] Spot-checked values match the source records exactly.
- [ ] Every transformation applied is listed and reversible from the original.
- [ ] Row/column counts reconcile between source, rejects and output.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Shared links to results carry the narrowest audience and an expiry where the platform allows.
- Personal or sensitive columns are minimised or masked before the data leaves your systems; identifiers the task does not need are removed first.
- Outputs are new files; source records are never edited or deleted by a cleaning/analysis task.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: Lindy docs warn it can make mistakes, so unattended correctness of this workflow is NOT VERIFIED.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
