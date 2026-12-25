---
name: genspark-invoice-reconciliation-analyst
description: Reconcile invoices against payments and flag mismatches with evidence. Use with Genspark via Super Agent or the named Genspark tool.
---

# Invoice reconciliation analyst — Genspark

[Genspark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

Reconcile invoices against payments and flag mismatches with evidence.

## Inputs

- invoice list
- payment records

## Steps

1. Start from a prompt that already worked twice; do not skill-ify a guess.
2. Name the skill for its outcome so it is found at the moment of need.
3. Specify the reconciliation report format precisely enough that two runs are comparable.
4. Add the stop conditions: when to ask, when to refuse, when to hand back.
5. Share it only with the audience whose data and permissions it assumes.

## Approval gate

Set a credit ceiling for the job before it starts and approve any top-up personally. Task costs vary by model and media; turn off auto-reload until one full billing cycle has been seen.

## Evidence of completion

- The reconciliation report exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the reconciliation report were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final reconciliation report are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

Invented example, using this skill exactly as written — reconcile invoices against payments and flag mismatches with evidence:

- **Input:** invoice list and payment records — concretely, a list covering Friday 12 June to the end of that month, including one item of $796 from Harbour Legal and one suspiciously round $250 entry with no receipt.
- **Run:** the run follows the steps above, beginning: start from a prompt that already worked twice; do not skill-ify a guess; the step that decides quality here is: name the skill for its outcome so it is found at the moment of need.
- **Output:** reconciliation report, covering the case above, with Lucia Ferrer named as owner of the next action and anything unresolved listed as an open question rather than smoothed over.
- **Human gate:** nothing leaves this run until Lucia Ferrer has checked the output against the source material named under Input.

## Failure modes and recovery

- **Totals that do not reconcile.** Symptom: the headline total differs from the sum of the listed rows because a row was edited after the total was computed. Recovery: recompute from the rows, show the arithmetic, and never hand-adjust a total to match an expected figure.
- **Currency, tax, or period silently mixed.** Symptom: figures from two currencies, or gross and net amounts, are added together as if comparable. Recovery: label every figure with currency, tax basis, and period, and refuse to total across labels.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "specify the reconciliation report format precisely enough that two runs are comparable" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: invoice list.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Credit burn on a long run.** Symptom: a Super Agent job keeps regenerating volume instead of the agreed artefact and consumes the credit ceiling quietly. Recovery: require a checkpoint outline before the full run, state the credit ceiling in the brief, and stop a run that is producing volume rather than the artefact.

## Verification checklist

- [ ] The reconciliation report exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the reconciliation report were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final reconciliation report are filed together so the run can be reproduced or audited.
- [ ] Spot-check the largest figure and one random figure against the source document, not against the summary.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- No payment, purchase, top-up, or price commitment is made inside this skill; amounts above the ceiling you set stop the run for your explicit yes.
- Genspark boundary ([Safety and privacy](../../safety-and-privacy.md), "Rules that prevent most harm"): approval gates for spending, sending in your name, booking, and account changes, plus least-privilege connections and no secrets in chat.
- Least access for this job: the following are in scope — invoice list and payment records — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: set a credit ceiling for the job before it starts and approve any top-up personally.

## Capability basis

This skill rests on documented Genspark capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents AI Sheets and Super Agent jobs for analysis work, with credit cost varying by task and model. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Rules that prevent most harm"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: team pricing and credit allowances conflicted across official pages and are NOT VERIFIED here — in-product pricing wins over this page.

## Limits and NOT VERIFIED

- Credit costs vary and flagship models and media use credits; Free Quota is capped weekly and fair-use limits apply.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
