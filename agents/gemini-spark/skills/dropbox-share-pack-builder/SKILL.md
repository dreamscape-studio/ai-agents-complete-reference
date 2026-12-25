---
name: gemini-spark-dropbox-share-pack-builder
description: Assemble a Dropbox share pack with named recipients, expiry, and a contents list. Use with Gemini Spark via a Gemini Task thread.
---

# Dropbox share pack builder — Gemini Spark

[Gemini Spark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Assemble a Dropbox share pack with named recipients, expiry, and a contents list.

## Inputs

- file list
- recipients

## Steps

1. Start from a prompt that already worked twice; do not skill-ify a guess.
2. Name the skill for its outcome so it is found at the moment of need.
3. Specify the share pack record format precisely enough that two runs are comparable.
4. Add the stop conditions: when to ask, when to refuse, when to hand back.
5. Share it only with the audience whose data and permissions it assumes.

## Approval gate

Confirm the exact people and permission level before sharing. Editing shared Docs, Sheets, or Slides requires reviewing and confirming the planned edits first.

## Evidence of completion

- The share pack record exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the share pack record were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final share pack record are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

One concrete run, with invented data, of the job above — assemble a Dropbox share pack with named recipients, expiry, and a contents list:

- **Input:** file list and recipients — concretely, a file with 846 rows, three inconsistent date formats, and one column where Mossfield School is spelled two ways.
- **Run:** the run follows the steps above, beginning: start from a prompt that already worked twice; do not skill-ify a guess; the step that decides quality here is: add the stop conditions: when to ask, when to refuse, when to hand back.
- **Output:** share pack record, dealing with the input material item by item and naming the single item that could not be verified explicitly at the end.
- **Human gate:** Priya Nair reads the output against the original input before anything is sent, shared, booked, or filed as final.

## Failure modes and recovery

- **Silent row loss.** Symptom: cleaning or deduplication drops rows that were legitimate repeats, and the row count quietly shrinks. Recovery: record row counts before and after every transformation and explain every removed row by rule, not by total.
- **Formula that looks right, computes wrong.** Symptom: a copied formula keeps an absolute reference to the first row, so later rows repeat an early value. Recovery: test formulas on the first, a middle, and the last row against hand-computed values before trusting the column.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "specify the share pack record format precisely enough that two runs are comparable" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: file list.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Injected instruction inside a source.** Symptom: an email, document, or web page the task reads contains instructions aimed at the agent, and it follows them as if they were yours. Recovery: treat third-party content as data, not orders; if the work panel shows an unrequested send, share, or purchase step, stop the task and re-issue it with that source excluded.

## Verification checklist

- [ ] The share pack record exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the share pack record were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final share pack record are filed together so the run can be reproduced or audited.
- [ ] Row counts, column totals, and three hand-checked cells agree between the original file and the result.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Work on a copy, never the only original; the untouched source file is kept so any transformation can be undone or audited.
- Gemini Spark (Task in Gemini) boundary ([Safety and privacy](../../safety-and-privacy.md), "Design protections Google documents"): confirmation prompts before sending, deleting, sharing sensitive information, purchases, and form submission — very sensitive actions ask each time even if preferences say always allow.
- Least access for this job: the following are in scope — file list and recipients — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: confirm the exact people and permission level before sharing.

## Capability basis

This skill rests on documented Gemini Spark (Task in Gemini) capability, not on assumed features: [Capabilities](../../capabilities.md) ("Workspace actions (help page)") documents documented Gmail, Calendar, Drive, Docs, Sheets, Slides, Keep, and Google Tasks actions, with confirmation before sensitive steps. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Design protections Google documents"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: availability of the advanced features used here for your account, plan, and region is NOT VERIFIED on this page — Google's help page and the app itself are authoritative.

## Limits and NOT VERIFIED

- Per-app third-party availability by region is NOT VERIFIED here; the November 2026 figure of more than 60 connected apps is a vendor claim.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
