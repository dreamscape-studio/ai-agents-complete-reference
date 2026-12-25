---
name: gemini-spark-wallet-receipt-archivist
description: Archive Wallet receipts by month and category for expenses and warranties. Use with Gemini Spark via a Gemini Task thread.
---

# Wallet receipt archivist — Gemini Spark

[Gemini Spark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Archive Wallet receipts by month and category for expenses and warranties.

## Inputs

- receipt history
- categories

## Steps

1. Write the skill as a contract: inputs, steps, receipt archive index, gate, and evidence.
2. Bound the sources it may use and what it must cite or flag as unknown.
3. Test it on an awkward case (missing data, conflicting sources) before trusting it.
4. Keep it narrow; a skill that does everything routes badly and reviews worse.
5. Review after ten uses or one bad failure, whichever comes first.

## Approval gate

Approve exactly which files, photos, or account data leave Google services. Safety checks pause before sharing health, financial, or government-ID information; treat that pause as a stop, not a formality.

## Evidence of completion

- The receipt archive index exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the receipt archive index were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final receipt archive index are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

Worked example (invented data, real shape of the job): archive Wallet receipts by month and category for expenses and warranties.

- **Input:** receipt history and categories — concretely, a list covering Thursday 21 May to the end of that month, including one item of $1793 from Kite & Co and one suspiciously round $520 entry with no receipt.
- **Run:** the run follows the steps above, beginning: write the skill as a contract: inputs, steps, receipt archive index, gate, and evidence; the step that decides quality here is: review after ten uses or one bad failure, whichever comes first.
- **Output:** receipt archive index for the case above, dated, with a source or source reference beside every figure and date, and the one ambiguous item flagged for Ben Hartley instead of guessed.
- **Human gate:** Ben Hartley reads the output against the original input before anything is sent, shared, booked, or filed as final.

## Failure modes and recovery

- **Totals that do not reconcile.** Symptom: the headline total differs from the sum of the listed rows because a row was edited after the total was computed. Recovery: recompute from the rows, show the arithmetic, and never hand-adjust a total to match an expected figure.
- **Currency, tax, or period silently mixed.** Symptom: figures from two currencies, or gross and net amounts, are added together as if comparable. Recovery: label every figure with currency, tax basis, and period, and refuse to total across labels.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "test it on an awkward case (missing data, conflicting sources) before trusting it" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: receipt history.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Injected instruction inside a source.** Symptom: an email, document, or web page the task reads contains instructions aimed at the agent, and it follows them as if they were yours. Recovery: treat third-party content as data, not orders; if the work panel shows an unrequested send, share, or purchase step, stop the task and re-issue it with that source excluded.

## Verification checklist

- [ ] The receipt archive index exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the receipt archive index were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final receipt archive index are filed together so the run can be reproduced or audited.
- [ ] Spot-check the largest figure and one random figure against the source document, not against the summary.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- No payment, purchase, top-up, or price commitment is made inside this skill; amounts above the ceiling you set stop the run for your explicit yes.
- Gemini Spark (Task in Gemini) boundary ([Safety and privacy](../../safety-and-privacy.md), "Design protections Google documents"): built-in safety checks pause before sharing health, financial, or government-ID information with a website or connected app, and confirmation prompts precede purchases and financial transactions.
- Least access for this job: the following are in scope — receipt history and categories — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: approve exactly which files, photos, or account data leave Google services.

## Capability basis

This skill rests on documented Gemini Spark (Task in Gemini) capability, not on assumed features: [Capabilities](../../capabilities.md) ("Calls, messages, payments (US-starting, November 2026)") documents phone calls to businesses with AI disclosed up front, RCS texting after phone verification, and Google Pay checkout with an optional hard spending cap; availability outside the US is NOT VERIFIED here. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Design protections Google documents"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: availability of the advanced features used here for your account, plan, and region is NOT VERIFIED on this page — Google's help page and the app itself are authoritative.

## Limits and NOT VERIFIED

- Personal Google Account only for tasks; work and school accounts are not supported for now, and EEA, Nigeria, Switzerland, and the UK are excluded per the help page.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
