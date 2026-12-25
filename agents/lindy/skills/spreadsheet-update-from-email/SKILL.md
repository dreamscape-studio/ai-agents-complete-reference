---
name: spreadsheet-update-from-email
description: "Spreadsheet Update From Email skill."
---

# Lindy — Spreadsheet update from email

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Figures arrive by email and belong in a sheet. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Sheet (e.g. Google Sheets)
- column map
- sender allowlist

## Workflow

1. Parse only from allowlisted senders
2. Show proposed cell changes before writing
3. Keep a change log with source email link
4. Flag figures that move beyond a sanity threshold

## Guardrail

Never overwrite formulas with values; write to input cells only.

## Evidence of done

Change log with before/after and source. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

One misread decimal corrupts a quarter; sanity thresholds catch most.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.
## Worked example

Take a concrete case — a messy export with duplicate rows, three date formats and a column nobody can define, which must become one trustworthy table before anyone charts it.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- Sheet (e.g. Google Sheets).
- Column map.
- Sender allowlist.

The ask, stated plainly: "Figures arrive by email and belong in a sheet." — with a ceiling of $60 where money is involved, a decision needed within 48 hours, and Thursday as the hard deadline.

Lindy works the reversible steps first — in this skill that includes: keep a change log with source email link. It reports options and evidence before any committing step, not after.

Approval moment: Never overwrite formulas with values; write to input cells only. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Change log with before/after and source. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** One misread decimal corrupts a quarter; sanity thresholds catch most. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Chart that misleads by design.** A truncated axis, cherry-picked window or wrong aggregation flatters the story. Recovery: re-plot from the cleaned table with full axes and stated windows, and check totals against the source.
- **Original overwritten.** The only copy of the source file is edited in place. Recovery: work on copies, keep the original read-only, and version every output with its transformation log.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: change log with before/after and source.
- [ ] Approval gate respected: never overwrite formulas with values; write to input cells only. Confirm the approval you gave matches what was actually executed.
- [ ] Row/column counts reconcile between source, rejects and output.
- [ ] Spot-checked values match the source records exactly.
- [ ] Every transformation applied is listed and reversible from the original.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Outputs are new files; source records are never edited or deleted by a cleaning/analysis task.
- Shared links to results carry the narrowest audience and an expiry where the platform allows.
- Personal or sensitive columns are minimised or masked before the data leaves your systems; identifiers the task does not need are removed first.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: Lindy docs warn it can make mistakes, so unattended correctness of this workflow is NOT VERIFIED.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
