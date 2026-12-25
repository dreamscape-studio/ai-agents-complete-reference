---
name: notion-knowledge-sync
description: "Notion Knowledge Sync skill."
---

# Lindy — Notion knowledge sync

[Lindy overview](../../README.md) | [skills index](../../skills/README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md)

## When to use this skill

Decisions in Slack should land in Notion, and vice versa. This is a Lindy-specific workflow: it assumes the AI-teammate model — Lindy working from Slack/Teams and connected tools (inbox, calendar, CRM, documents) with approval guardrails — rather than a standalone chatbot prompt.

## Inputs to prepare

- Notion workspace areas
- page owners
- sync direction

## Workflow

1. Decide the single source of truth per topic
2. Sync decisions with links back to threads
3. Avoid duplicating whole pages into chat
4. Review stale pages monthly

## Guardrail

Two live copies guarantee divergence; link, do not copy.

## Evidence of done

Sync log with page links and owners. If Lindy cannot produce this evidence, treat the task as not done and ask what it actually did.

## Common pitfall

Notion pages edited by both humans and agent need an owner per page.

## Cost note

Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Estimate the credit band before running this at scale, and check the real pool in workspace Billing — official pricing pages conflicted on entry price/credits on 2026-12-25.
## Worked example

Worked through one real-shaped case: a messy export with duplicate rows, three date formats and a column nobody can define, which must become one trustworthy table before anyone charts it.

You hand Lindy the brief in one message, supplying exactly the inputs this skill names:

- Notion workspace areas.
- Page owners.
- Sync direction.

The instruction names the outcome ("Decisions in Slack should land in Notion, and vice versa."), the ceiling (£180 where money applies), the decision point (within 48 hours) and the deadline (Thursday).

Lindy works the reversible steps first — in this skill that includes: avoid duplicating whole pages into chat. It reports options and evidence before any committing step, not after.

Approval moment: Two live copies guarantee divergence; link, do not copy. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: Sync log with page links and owners. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Notion pages edited by both humans and agent need an owner per page. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Chart that misleads by design.** A truncated axis, cherry-picked window or wrong aggregation flatters the story. Recovery: re-plot from the cleaned table with full axes and stated windows, and check totals against the source.
- **Original overwritten.** The only copy of the source file is edited in place. Recovery: work on copies, keep the original read-only, and version every output with its transformation log.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: sync log with page links and owners.
- [ ] Approval gate respected: two live copies guarantee divergence; link, do not copy. Confirm the approval you gave matches what was actually executed.
- [ ] Spot-checked values match the source records exactly.
- [ ] Every transformation applied is listed and reversible from the original.
- [ ] Row/column counts reconcile between source, rejects and output.
- [ ] Cost accounted: credits drawn from the shared monthly pool and seats consumed, checked in workspace Billing, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Outputs are new files; source records are never edited or deleted by a cleaning/analysis task.
- Shared links to results carry the narrowest audience and an expiry where the platform allows.
- Personal or sensitive columns are minimised or masked before the data leaves your systems; identifiers the task does not need are removed first.
- Lindy acts inside shared Slack/Teams threads where anyone using it takes a billed seat; keep write actions behind the approval guardrails and never let a shared channel become an unreviewed send path.

## Documented capability grounding

The documented surface for this skill, per [capabilities](../../capabilities.md) and the surface note above, is: Work draws on the shared monthly credit pool and every active user takes a seat; monthly credits expire and actions pause when the pool empties (documented). Anything beyond that documented surface is NOT VERIFIED — confirm it on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Lindy: official pricing pages conflicted on entry price/credits on the check date, so exact credit cost is NOT VERIFIED until checked in workspace Billing.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
