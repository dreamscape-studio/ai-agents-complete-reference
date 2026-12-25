---
name: genspark-vendor-comparison-sheet
description: Use Genspark to produce a vendor comparison sheet with criteria weights, evidence links and total cost rows, with credit budgeting and source checking built in.
---

# Vendor Comparison Sheet with Genspark

> Unofficial community reference, checked 2026-12-25. Original writing under the repository MIT licence. Genspark capabilities below are documented claims, not independent proof; unconfirmed items are marked NOT VERIFIED. In-product pricing and limits win over this page.

## When this skill applies

Reach for this when the output must be a file someone else can open, edit and challenge, not a chat answer that evaporates. The target output is a vendor comparison sheet with criteria weights, evidence links and total cost rows.

## Inputs to gather first

- Candidate vendors, must-have requirements and budget ceiling
- Your credit ceiling for this job and which mode (Free Quota-eligible or credit-consuming) you expect to use.
- The approval gate: what Genspark may finish alone, and what waits for your explicit yes.

## Workflow

1. Write the brief in one paragraph: audience, deliverable, deadline, and the decision or action the output must support.
2. Ask for an outline or plan first and approve it before full generation; outlines are cheap, regenerations are not.
3. Generate the first full version of a vendor comparison sheet with criteria weights, evidence links and total cost rows, keeping source material you supplied separate from anything retrieved.
4. Run a source pass: every load-bearing claim gets a dated, openable source, or is rewritten as an opinion or removed.
5. Run an acceptance pass against the checks below, then request one targeted revision listing exact fixes, not a vague redo.
6. Export both the final file and the editable source, and record credits spent beside the deliverable.

## Acceptance checks

- Total cost includes fees and credits, not headline price; weights sum to 100
- The file opens outside Genspark and survives being forwarded to its real audience.
- Unknowns are marked as unknown; nothing plausible-sounding fills a gap silently.

## Credit discipline

Vendor pricing pages change; date every price and recheck before signing anything. Estimate cost before starting, prefer Free Quota-eligible modes for drafts where the plan allows, and stop a run that is producing volume instead of the agreed artefact.

## Stop conditions

Stop and take over manually if sources cannot be opened, if the output invents numbers or references, or if the next step would send, publish, book or spend without your approval.

## Worked example

Worked example (invented data, real shape of the job): reach for this when the output must be a file someone else can open, edit and challenge, not a chat answer that evaporates.

- **Input:** candidate vendors, must-have requirements and budget ceiling, your credit ceiling for this job and which mode (Free Quota-eligible or credit-consuming) you expect to use, and the approval gate: what Genspark may finish alone, and what waits for your explicit yes — concretely, a file with 2972 rows, three inconsistent date formats, and one column where Harbour Legal is spelled two ways.
- **Run:** the run follows the steps above, beginning: write the brief in one paragraph: audience, deliverable, deadline, and the decision or action the output must support; the step that decides quality here is: generate the first full version of a vendor comparison sheet with criteria weights, evidence links and total cost rows, keeping source material you supplied separate from anything retrieved.
- **Output:** vendor comparison sheet with criteria weights, evidence links and total cost rows, covering the case above, with Priya Nair named as owner of the next action and anything unresolved listed as an open question rather than smoothed over.
- **Human gate:** Priya Nair approves the exact output — not a summary of it — before it is used.

## Failure modes and recovery

- **Silent row loss.** Symptom: cleaning or deduplication drops rows that were legitimate repeats, and the row count quietly shrinks. Recovery: record row counts before and after every transformation and explain every removed row by rule, not by total.
- **Formula that looks right, computes wrong.** Symptom: a copied formula keeps an absolute reference to the first row, so later rows repeat an early value. Recovery: test formulas on the first, a middle, and the last row against hand-computed values before trusting the column.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "run a source pass: every load-bearing claim gets a dated, openable source, or is rewritten as an opinion or removed" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: candidate vendors, must-have requirements and budget ceiling.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Credit burn on a long run.** Symptom: a Super Agent job keeps regenerating volume instead of the agreed artefact and consumes the credit ceiling quietly. Recovery: require a checkpoint outline before the full run, state the credit ceiling in the brief, and stop a run that is producing volume rather than the artefact.

## Verification checklist

- [ ] Total cost includes fees and credits, not headline price; weights sum to 100.
- [ ] The file opens outside Genspark and survives being forwarded to its real audience.
- [ ] Unknowns are marked as unknown; nothing plausible-sounding fills a gap silently.
- [ ] Row counts, column totals, and three hand-checked cells agree between the original file and the result.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Work on a copy, never the only original; the untouched source file is kept so any transformation can be undone or audited.
- Genspark boundary ([Safety and privacy](../../safety-and-privacy.md), "Rules that prevent most harm"): approval gates for spending, sending in your name, booking, and account changes, plus least-privilege connections and no secrets in chat.
- Least access for this job: the following are in scope — candidate vendors, must-have requirements and budget ceiling, your credit ceiling for this job and which mode (Free Quota-eligible or credit-consuming) you expect to use, and the approval gate: what Genspark may finish alone, and what waits for your explicit yes — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: stop and take over manually if sources cannot be opened, if the output invents numbers or references, or if the next step would send, publish, book or spend without your approval.

## Capability basis

This skill rests on documented Genspark capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents AI Sheets and Super Agent jobs for analysis work, with credit cost varying by task and model. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Rules that prevent most harm"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: team pricing and credit allowances conflicted across official pages and are NOT VERIFIED here — in-product pricing wins over this page.
