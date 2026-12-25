---
name: gemini-spark-form-filling-preparer
description: Prepare form answers from source documents for human entry, flagging fields needing judgement. Use with Gemini Spark via a Gemini Task thread.
---

# Form filling preparer — Gemini Spark

[Gemini Spark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Prepare form answers from source documents for human entry, flagging fields needing judgement.

## Inputs

- form fields
- source documents

## Steps

1. State the trigger: the situation where this skill should be invoked, and where it should not.
2. Give a Gemini Task thread the inputs and the exact shape of the form answer sheet, with one good example if you have it.
3. Run it supervised on a real case and correct the instruction, not only the output.
4. Encode the approval gate and the never-do list inside the skill itself.
5. Version the skill: date, owner, and what changed, so regressions are traceable.

## Approval gate

Approve exactly which files, photos, or account data leave Google services. Safety checks pause before sharing health, financial, or government-ID information; treat that pause as a stop, not a formality.

## Evidence of completion

- The form answer sheet exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the form answer sheet were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final form answer sheet are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

One concrete run, with invented data, of the job above — prepare form answers from source documents for human entry, flagging fields needing judgement:

- **Input:** form fields and source documents — concretely, a file with 2137 rows, three inconsistent date formats, and one column where Mossfield School is spelled two ways.
- **Run:** the run follows the steps above, beginning: give a Gemini Task thread the inputs and the exact shape of the form answer sheet, with one good example if you have it; corrections are made to the instruction itself, not only the output, and the approval gate is encoded in the skill before it is trusted again.
- **Output:** form answer sheet, dealing with the input material item by item and naming the single item that could not be verified explicitly at the end.
- **Human gate:** Elena Rossi reads the output against the original input before anything is sent, shared, booked, or filed as final.

## Failure modes and recovery

- **Silent row loss.** Symptom: cleaning or deduplication drops rows that were legitimate repeats, and the row count quietly shrinks. Recovery: record row counts before and after every transformation and explain every removed row by rule, not by total.
- **Formula that looks right, computes wrong.** Symptom: a copied formula keeps an absolute reference to the first row, so later rows repeat an early value. Recovery: test formulas on the first, a middle, and the last row against hand-computed values before trusting the column.
- **Scheduling before a watched run.** Symptom: the wording is put on a schedule although it has never been watched end to end, so its first failure happens unattended. Recovery: run it once supervised, inspect the work panel, fix the wording, and only then schedule it with a clear trigger and stop condition.
- **Stale or wrong input: form fields.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Injected instruction inside a source.** Symptom: an email, document, or web page the task reads contains instructions aimed at the agent, and it follows them as if they were yours. Recovery: treat third-party content as data, not orders; if the work panel shows an unrequested send, share, or purchase step, stop the task and re-issue it with that source excluded.

## Verification checklist

- [ ] The form answer sheet exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the form answer sheet were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final form answer sheet are filed together so the run can be reproduced or audited.
- [ ] Row counts, column totals, and three hand-checked cells agree between the original file and the result.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Work on a copy, never the only original; the untouched source file is kept so any transformation can be undone or audited.
- Gemini Spark (Task in Gemini) boundary ([Safety and privacy](../../safety-and-privacy.md), "Design protections Google documents"): confirmation prompts before sending, deleting, sharing sensitive information, purchases, and form submission — very sensitive actions ask each time even if preferences say always allow.
- Least access for this job: the following are in scope — form fields and source documents — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: approve exactly which files, photos, or account data leave Google services.

## Capability basis

This skill rests on documented Gemini Spark (Task in Gemini) capability, not on assumed features: [Capabilities](../../capabilities.md) ("Browser and computer work") documents tasks interacting with websites through local Chrome (signed-in sites, device awake) or a remote cloud browser that pauses for sign-in takeover. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Design protections Google documents"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: availability of the advanced features used here for your account, plan, and region is NOT VERIFIED on this page — Google's help page and the app itself are authoritative.

## Limits and NOT VERIFIED

- Personal Google Account only for tasks; work and school accounts are not supported for now, and EEA, Nigeria, Switzerland, and the UK are excluded per the help page.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
