---
name: genspark-invoice-reconciliation
description: Use Genspark to produce an invoice reconciliation sheet matching invoices, payments and exceptions, with credit budgeting and source checking built in.
---

# Invoice Reconciliation with Genspark

> Unofficial community reference, checked 2026-12-25. Original writing under the repository MIT licence. Genspark capabilities below are documented claims, not independent proof; unconfirmed items are marked NOT VERIFIED. In-product pricing and limits win over this page.

## When this skill applies

This fits work where Genspark produces the artefact and you remain the approver of record. The target output is an invoice reconciliation sheet matching invoices, payments and exceptions.

## Inputs to gather first

- Invoice list, payment records and matching rules
- Your credit ceiling for this job and which mode (Free Quota-eligible or credit-consuming) you expect to use.
- The approval gate: what Genspark may finish alone, and what waits for your explicit yes.

## Workflow

1. Write the brief in one paragraph: audience, deliverable, deadline, and the decision or action the output must support.
2. Ask for an outline or plan first and approve it before full generation; outlines are cheap, regenerations are not.
3. Generate the first full version of an invoice reconciliation sheet matching invoices, payments and exceptions, keeping source material you supplied separate from anything retrieved.
4. Run a source pass: every load-bearing claim gets a dated, openable source, or is rewritten as an opinion or removed.
5. Run an acceptance pass against the checks below, then request one targeted revision listing exact fixes, not a vague redo.
6. Export both the final file and the editable source, and record credits spent beside the deliverable.

## Acceptance checks

- Every exception is listed with amount and age; matched totals reconcile
- The file opens outside Genspark and survives being forwarded to its real audience.
- Unknowns are marked as unknown; nothing plausible-sounding fills a gap silently.

## Credit discipline

Financial matching errors compound; spot-check the largest matches by hand. Estimate cost before starting, prefer Free Quota-eligible modes for drafts where the plan allows, and stop a run that is producing volume instead of the agreed artefact.

## Stop conditions

Stop and take over manually if sources cannot be opened, if the output invents numbers or references, or if the next step would send, publish, book or spend without your approval.

## Worked example

Invented example, using this skill exactly as written — use Genspark to produce an invoice reconciliation sheet matching invoices, payments and exceptions, with credit budgeting and source checking built in:

- **Input:** invoice list, payment records and matching rules, your credit ceiling for this job and which mode (Free Quota-eligible or credit-consuming) you expect to use, and the approval gate: what Genspark may finish alone, and what waits for your explicit yes — concretely, a list covering Wednesday 6 May to the end of that month, including one item of $517 from Fernwood Clinic and one suspiciously round $762 entry with no receipt.
- **Run:** the run follows the steps above, beginning: write the brief in one paragraph: audience, deliverable, deadline, and the decision or action the output must support; the step that decides quality here is: run a source pass: every load-bearing claim gets a dated, openable source, or is rewritten as an opinion or removed.
- **Output:** invoice reconciliation sheet matching invoices, payments and exceptions, dealing with the input material item by item and naming the single item that could not be verified explicitly at the end.
- **Human gate:** nothing leaves this run until Lucia Ferrer has checked the output against the source material named under Input.

## Failure modes and recovery

- **Totals that do not reconcile.** Symptom: the headline total differs from the sum of the listed rows because a row was edited after the total was computed. Recovery: recompute from the rows, show the arithmetic, and never hand-adjust a total to match an expected figure.
- **Currency, tax, or period silently mixed.** Symptom: figures from two currencies, or gross and net amounts, are added together as if comparable. Recovery: label every figure with currency, tax basis, and period, and refuse to total across labels.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "run a source pass: every load-bearing claim gets a dated, openable source, or is rewritten as an opinion or removed" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: invoice list, payment records and matching rules.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Credit burn on a long run.** Symptom: a Super Agent job keeps regenerating volume instead of the agreed artefact and consumes the credit ceiling quietly. Recovery: require a checkpoint outline before the full run, state the credit ceiling in the brief, and stop a run that is producing volume rather than the artefact.

## Verification checklist

- [ ] Every exception is listed with amount and age; matched totals reconcile.
- [ ] The file opens outside Genspark and survives being forwarded to its real audience.
- [ ] Unknowns are marked as unknown; nothing plausible-sounding fills a gap silently.
- [ ] Spot-check the largest figure and one random figure against the source document, not against the summary.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- No payment, purchase, top-up, or price commitment is made inside this skill; amounts above the ceiling you set stop the run for your explicit yes.
- Genspark boundary ([Safety and privacy](../../safety-and-privacy.md), "Rules that prevent most harm"): approval gates for spending, sending in your name, booking, and account changes, plus least-privilege connections and no secrets in chat.
- Least access for this job: the following are in scope — invoice list, payment records and matching rules, your credit ceiling for this job and which mode (Free Quota-eligible or credit-consuming) you expect to use, and the approval gate: what Genspark may finish alone, and what waits for your explicit yes — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: stop and take over manually if sources cannot be opened, if the output invents numbers or references, or if the next step would send, publish, book or spend without your approval.

## Capability basis

This skill rests on documented Genspark capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents AI Sheets and Super Agent jobs for analysis work, with credit cost varying by task and model. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Rules that prevent most harm"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: team pricing and credit allowances conflicted across official pages and are NOT VERIFIED here — in-product pricing wins over this page.
