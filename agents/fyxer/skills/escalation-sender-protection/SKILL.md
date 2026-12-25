---
name: fyxer-escalation-sender-protection
description: Protect named escalation senders from ever being filed away, whatever category their mail resembles. Use with Fyxer via the Fyxer hub, Slack, Teams, or email.
---

# Escalation sender protection — Fyxer

[Fyxer reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Protect named escalation senders from ever being filed away, whatever category their mail resembles.

## Inputs

- escalation sender list
- category rules

## Steps

1. Write the skill as a contract: inputs, steps, protected sender list, gate, and evidence.
2. Bound the sources it may use and what it must cite or flag as unknown.
3. Test it on an awkward case (missing data, conflicting sources) before trusting it.
4. Keep it narrow; a skill that does everything routes badly and reviews worse.
5. Review after ten uses or one bad failure, whichever comes first.

## Approval gate

Read-only ask: no approval needed to read the answer, but a human verifies it against the source thread or recording before acting on it.

## Evidence of completion

- The protected sender list exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the protected sender list were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final protected sender list are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

One concrete run, with invented data, of the job above — protect named escalation senders from ever being filed away, whatever category their mail resembles:

- **Input:** escalation sender list and category rules — concretely, a file with 2224 rows, three inconsistent date formats, and one column where Harbour Legal is spelled two ways.
- **Run:** the run follows the steps above, beginning: write the skill as a contract: inputs, steps, protected sender list, gate, and evidence; the step that decides quality here is: bound the sources it may use and what it must cite or flag as unknown.
- **Output:** protected sender list, covering the case above, with Jonas Weber named as owner of the next action and anything unresolved listed as an open question rather than smoothed over.
- **Human gate:** Jonas Weber reads the output against the original input before anything is sent, shared, booked, or filed as final.

## Failure modes and recovery

- **Silent row loss.** Symptom: cleaning or deduplication drops rows that were legitimate repeats, and the row count quietly shrinks. Recovery: record row counts before and after every transformation and explain every removed row by rule, not by total.
- **Formula that looks right, computes wrong.** Symptom: a copied formula keeps an absolute reference to the first row, so later rows repeat an early value. Recovery: test formulas on the first, a middle, and the last row against hand-computed values before trusting the column.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "test it on an awkward case (missing data, conflicting sources) before trusting it" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: escalation sender list.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Draft trusted because it sounds like you.** Symptom: tone-matching makes a wrong promise read confidently, so the draft is sent after a skim. Recovery: review drafts for factual commitments — names, numbers, dates, attachments — not for tone, and send only what you could defend from the source thread.

## Verification checklist

- [ ] The protected sender list exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the protected sender list were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final protected sender list are filed together so the run can be reproduced or audited.
- [ ] Row counts, column totals, and three hand-checked cells agree between the original file and the result.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Work on a copy, never the only original; the untouched source file is kept so any transformation can be undone or audited.
- Fyxer boundary ([Safety and privacy](../../safety-and-privacy.md), "Training and data use — read carefully"): data is stated never to be sold and third-party providers cannot train on it, but Fyxer's own model training is opt-out and its help centre describes keeping copies of emails for 12 months — exact retention for recordings, transcripts, chat, and Spaces is NOT VERIFIED here.
- Least access for this job: the following are in scope — escalation sender list and category rules — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: read-only ask: no approval needed to read the answer, but a human verifies it against the source thread or recording before acting on it.

## Capability basis

This skill rests on documented Fyxer capability, not on assumed features: [Capabilities](../../capabilities.md) ("Email: labels first, drafts second") documents incoming mail sorted into categories such as To respond, FYI, and Marketing, with reply drafts left in your drafts for your review — Fyxer states it does not send email on your behalf. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Training and data use — read carefully"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: exact credit cost of this run and plan gating for every sub-feature used here are NOT VERIFIED on this page — check fyxer.com/pricing and your account before relying on them.

## Limits and NOT VERIFIED

- Retrieval completeness across old mail and meetings is NOT VERIFIED; absence from an answer is not proof of absence.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
