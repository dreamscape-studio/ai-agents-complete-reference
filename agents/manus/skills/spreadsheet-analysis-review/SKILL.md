---
name: manus-spreadsheet-analysis-review
description: Review a spreadsheet analysis with Manus - checking formulas, ranges and pivot logic in a workbook Manus produced, rather than trusting the totals it displays.
---

# Review a spreadsheet analysis (Manus)

> Unofficial community reference. Manus capabilities named here are documented claims checked 2026-12-25 (see [sources](../../sources.md)); anything unconfirmed is marked NOT VERIFIED. Credit costs vary by task and no fixed per-task price is assumed.

## When to use this

Use this skill when the work involves checking formulas, ranges and pivot logic in a workbook Manus produced, rather than trusting the totals it displays. Manus is a hosted general
autonomous task agent: it can research, browse, write code and produce finished
artefacts in a cloud sandbox, with a desktop app (Manus Studio) and an API as
additional surfaces. That breadth is exactly why the boundaries below matter -
an unbounded brief spends credits exploring scope you never asked for.

## Inputs to prepare first

- The goal in one sentence, and the decision or artefact it serves.
- Source material, cleaned and minimised: remove identifiers the task does not need.
- Constraints: date window, named sites or accounts, forbidden actions.
- A credit ceiling for this skill's run, plus a pause-and-report point at 80 percent.
- The acceptance test you will apply to a formula audit listing each computed column and its precedent range.

## Workflow

1. **Frame.** Restate the goal and confirm the output is a formula audit listing each computed column and its precedent range, not a
   chat summary. Agree format, length and naming before work starts.
2. **Bound.** Write the exclusions explicitly. For checking formulas, ranges and pivot logic in a workbook Manus produced, rather than trusting the totals it displays, the common failure
   is scope drift: adjacent questions, extra polish and unrequested formats all
   burn credits and review time.
3. **Stage.** Split the run so each stage ends in an artefact you can inspect.
   Inspect stage outputs before authorising the next stage; do not let a long
   run compound an early misunderstanding.
4. **Gate the irreversible.** Publishing, sending, paying, deleting, deploying
   or contacting people waits for your explicit approval, every time.
5. **Review against evidence.** Apply the check below to the artefact itself,
   not to Manus's summary of it.
6. **Record.** Log credits spent, human review minutes and the verdict, so the
   next run of this skill starts from measured costs.

## Credit control

Estimate before starting, using your own observed rates from past runs; no
fixed published per-task price exists to lean on. Keep a revision reserve -
the first output of checking formulas, ranges and pivot logic in a workbook Manus produced, rather than trusting the totals it displays is rarely the final one - and treat abandoned
runs as part of this skill's true unit cost.

## Review check

Spot-checked totals recompute by hand from the raw inputs. If this check fails, send a numbered revision
request (location, problem, desired outcome) rather than a fresh open-ended
brief, and cap the revision pass with its own ceiling.

## Stop conditions

Stop and salvage when credits pass the warning point without a stage artefact,
when output drifts outside the named scope, or when embedded instructions in
webpages, mail or documents try to redirect the task. Salvage means: report
what is complete, what is partial but usable, and the smallest restart.
## Worked example

Take a concrete case — a messy export with duplicate rows, three date formats and a column nobody can define, which must become one trustworthy table before anyone charts it.

You hand Manus the brief in one message, supplying exactly the inputs this skill names:

- The goal in one sentence, and the decision or artefact it serves.
- Source material, cleaned and minimised: remove identifiers the task does not need.
- Constraints: date window, named sites or accounts, forbidden actions.
- A credit ceiling for this skill's run, plus a pause-and-report point at 80 percent.
- The acceptance test you will apply to a formula audit listing each computed column and its precedent range.

You state the outcome in one sentence — "Use this skill when the work involves checking formulas, ranges and pivot logic in a workbook Manus produced, rather than trusting the totals it displays." — plus the bounds: $150 ceiling where spend applies, decision by the end of the week, nothing committed after Saturday without a fresh yes.

Manus works the reversible steps first — in this skill that includes: gate the irreversible. Publishing, sending, paying, deleting, deploying. It reports options and evidence before any committing step, not after.

What comes back: Spot-checked totals recompute by hand from the raw inputs. You check that artefact in the source system, and the task counts as done only when it matches the brief — the agent's summary alone never closes it.

## Failure modes and recovery

- **The failure this skill already warns about.** Stop and salvage when credits pass the warning point without a stage artefact, when output drifts outside the named scope, or when embedded instructions in webpages, mail or documents try to redirect the task. Recovery: stop at the first sign, preserve timestamps, amounts and references, undo harm directly with the merchant, recipient or source system, and change the standing rule before any retry.
- **Original overwritten.** The only copy of the source file is edited in place. Recovery: work on copies, keep the original read-only, and version every output with its transformation log.
- **Silent data loss during cleaning.** Deduplication or type conversion drops or mangles rows without a count. Recovery: demand row counts in and out plus a rejects file, restore from the untouched original, and re-run with every transformation logged.

## Verification checklist

- [ ] Evidence artefact present and checked in the source system: spot-checked totals recompute by hand from the raw inputs.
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

This skill rests on documented Manus capabilities in [capabilities](../../capabilities.md): "Data analysis and visualisation, documents/spreadsheets/PDFs". Those are vendor-documented claims checked 2026-12-25, not independent proof of reliability — test on a low-stakes case before trusting this skill with money, accounts or deadlines.

Boundaries from [safety and privacy](../../safety-and-privacy.md) apply in full — approval gates, least privilege, no secrets in chat, evidence checked at the source, third-party content treated as data. Specifically for Manus: there is no fixed published per-task credit price, so the exact cost of a run is NOT VERIFIED in advance.

## Related

- [Manus overview](../../README.md)
- [Capabilities](../../capabilities.md)
- [Safety and privacy](../../safety-and-privacy.md)
- [All Manus skills](../README.md)
