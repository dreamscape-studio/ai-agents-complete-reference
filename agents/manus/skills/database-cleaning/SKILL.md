---
name: manus-database-cleaning
description: "Database cleaning delegation with Manus: cleaning a database extract with deduplication rules."
---

# Database cleaning delegation — Manus skill

> Unofficial community reference, checked 2026-12-25. Not affiliated with Manus or its maker. Original writing under the repository MIT licence. Vendor claims are documented claims, not independent proof; anything unconfirmed is marked NOT VERIFIED. See [capabilities](../../capabilities.md), [pricing and limits](../../pricing-and-limits.md) and [sources](../../sources.md).

## When to use

Use this when cleaning a database extract with deduplication rules. It is grounded in Manus's documented surfaces: Wide Research, long multi-step cloud-sandbox tasks, web/mobile/game builds, slides and media, data analysis, cloud browser and Browser Operator, automations, Mail Manus, connectors, Manus Studio and the API. If your case needs a surface beyond those, treat that part as NOT VERIFIED and test it on a low-stakes task first.

## Inputs

- The goal for cleaning a database extract with deduplication rules in one sentence, with deadline and timezone
- Source records or links Manus should work from, and what it must not use
- Budget, volume or time ceiling, and how it counts toward your monthly limit
- The must-not list: people, merchants, data or terms that are out of bounds
- Where the cleaned table with change log will be filed outside Manus

## Steps

1. Prepare the inputs below and state the goal for cleaning a database extract with deduplication rules in one sentence with its deadline and ceiling.
2. Let Manus do the reversible research and drafting steps, reporting gaps instead of guessing over them.
3. Check the draft or shortlist against the source before any committing step is attempted.
4. Pass the approval gate below explicitly; silence or a vague summary is never approval.
5. Verify the cleaned table with change log in the source system, log cost and outcome, and feed corrections back into standing rules.

## Approval gate

Stop and get an explicit yes before deleting records irreversibly. The approval request must show the exact action, recipient or merchant, full total or scope, timing, and cancellation or undo terms — never a vague summary. A first-time recipient, merchant, account or data class keeps its gate even if similar tasks were approved before.

## Evidence of done

Done means the cleaned table with change log exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Manus's summary alone. Log cost or credit use and review minutes beside it.

## Limits and NOT VERIFIED

- There is no fixed published per-task credit price, the upper credit-tier ladder is NOT VERIFIED, and continuity after the 2026 ownership disruption must not be assumed.
- Whether Manus supports every detail of this exact case is NOT VERIFIED; confirm on official pages or with a low-stakes test before relying on it for money, deadlines or other people's data.
- The specific risk to design against here is deleting records irreversibly; if it happens, stop, preserve evidence, undo harm directly with the source, and change the standing rule before retrying.
## Worked example

Worked through one real-shaped case: a messy export with duplicate rows, three date formats and a column nobody can define, which must become one trustworthy table before anyone charts it.

You hand Manus the brief in one message, supplying exactly the inputs this skill names:

- The goal for cleaning a database extract with deduplication rules in one sentence, with deadline and timezone.
- Source records or links Manus should work from, and what it must not use.
- Budget, volume or time ceiling, and how it counts toward your monthly limit.
- The must-not list: people, merchants, data or terms that are out of bounds.
- Where the cleaned table with change log will be filed outside Manus.

The ask, stated plainly: "Use this when cleaning a database extract with deduplication rules." — with a ceiling of £120 where money is involved, a decision needed inside ten days, and Thursday as the hard deadline.

Manus works the reversible steps first — in this skill that includes: check the draft or shortlist against the source before any committing step is attempted. It reports options and evidence before any committing step, not after.

Approval moment: Stop and get an explicit yes before deleting records irreversibly. In the example, that is the point where you see the exact action, total and terms and say yes or no — silence is not approval.

What comes back: the cleaned table with change log exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Manus's summary alone. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **Chart that misleads by design.** A truncated axis, cherry-picked window or wrong aggregation flatters the story. Recovery: re-plot from the cleaned table with full axes and stated windows, and check totals against the source.
- **Original overwritten.** The only copy of the source file is edited in place. Recovery: work on copies, keep the original read-only, and version every output with its transformation log.
- **Silent data loss during cleaning.** Deduplication or type conversion drops or mangles rows without a count. Recovery: demand row counts in and out plus a rejects file, restore from the untouched original, and re-run with every transformation logged.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: the cleaned table with change log exists and has been checked against the source system (merchant, bank, calendar, CRM, source app or file), not against Manus's summary alone.
- [ ] Approval gate respected: stop and get an explicit yes before deleting records irreversibly. Confirm the approval you gave matches what was actually executed.
- [ ] Row/column counts reconcile between source, rejects and output.
- [ ] Spot-checked values match the source records exactly.
- [ ] Every transformation applied is listed and reversible from the original.
- [ ] Cost accounted: credits spent on the run, logged beside the deliverable with your review minutes, compared with the ceiling set in the brief.
- [ ] Open items, uncertainties and anything marked NOT VERIFIED are listed explicitly rather than absorbed into a success summary.

## Safety boundaries

- Outputs are new files; source records are never edited or deleted by a cleaning/analysis task.
- Shared links to results carry the narrowest audience and an expiry where the platform allows.
- Personal or sensitive columns are minimised or masked before the data leaves your systems; identifiers the task does not need are removed first.
- Manus runs autonomously in a cloud sandbox and spends credits with no fixed per-task price; the credit ceiling and the review of artefacts (not summaries) are the hard boundaries of this skill.

## Documented capability grounding

No single documented capability in [capabilities](../../capabilities.md) maps cleanly onto this exact skill, so treat the fit as NOT VERIFIED: confirm the surface exists on official pages or with a low-stakes test before relying on it.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Manus: continuity after the 2026 ownership disruption must not be assumed; long-term availability is NOT VERIFIED.

Skill-specific limit already recorded above: There is no fixed published per-task credit price, the upper credit-tier ladder is NOT VERIFIED, and continuity after the 2026 ownership disruption must not be assumed.

## Related

- [All Manus skills](../README.md)
- [Manus overview](../../README.md)
- [Safety and privacy](../../safety-and-privacy.md)
