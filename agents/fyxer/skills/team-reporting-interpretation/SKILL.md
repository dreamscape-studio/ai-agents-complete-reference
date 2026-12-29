---
name: fyxer-team-reporting-interpretation
description: "Read team reporting without turning it into surveillance: workload signals, not inbox contents. Use with Fyxer via the Fyxer hub, Slack, Teams, or email."
---

# Team reporting interpretation — Fyxer

[Fyxer reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Read team reporting without turning it into surveillance: workload signals, not inbox contents.

## Inputs

- team report
- reporting policy

## Steps

1. Start from a prompt that already worked twice; do not skill-ify a guess.
2. Name the skill for its outcome so it is found at the moment of need.
3. Specify the reporting interpretation notes format precisely enough that two runs are comparable.
4. Add the stop conditions: when to ask, when to refuse, when to hand back.
5. Share it only with the audience whose data and permissions it assumes.

## Approval gate

The data owner approves which Spaces, threads, and recordings are in scope, and records the training opt-out setting. Exact retention for recordings, chat, and Spaces is NOT VERIFIED from public pages.

## Evidence of completion

- The reporting interpretation notes exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the reporting interpretation notes were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final reporting interpretation notes are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

One concrete run, with invented data, of the job above — read team reporting without turning it into surveillance: workload signals, not inbox contents:

- **Input:** team report and reporting policy — concretely, a thread from Priya Nair at Bluepeak Studio received Thursday 21 May, containing one direct question, one implied deadline, and one attachment.
- **Run:** the run follows the steps above, beginning: start from a prompt that already worked twice; do not skill-ify a guess; the step that decides quality here is: share it only with the audience whose data and permissions it assumes.
- **Output:** reporting interpretation notes for the case above, dated, with a source or source reference beside every figure and date, and the one ambiguous item flagged for Priya Nair instead of guessed.
- **Human gate:** Priya Nair reads the output against the original input before anything is sent, shared, booked, or filed as final.

## Failure modes and recovery

- **Confident draft, wrong commitment.** Symptom: the drafted reply sounds fluent but promises a date, price, or scope that the source thread never agreed. Recovery: check every commitment in the draft against the source thread before sending; delete or soften anything you cannot point to.
- **Right message, wrong audience.** Symptom: a reply is addressed to the whole thread, or a shared channel, when part of it was meant for one person. Recovery: confirm recipients and channel against the original thread, and split private content into a separate message.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "specify the reporting interpretation notes format precisely enough that two runs are comparable" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: team report.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Draft trusted because it sounds like you.** Symptom: tone-matching makes a wrong promise read confidently, so the draft is sent after a skim. Recovery: review drafts for factual commitments — names, numbers, dates, attachments — not for tone, and send only what you could defend from the source thread.

## Verification checklist

- [ ] The reporting interpretation notes exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the reporting interpretation notes were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final reporting interpretation notes are filed together so the run can be reproduced or audited.
- [ ] Recipient, subject or channel, and every date and number in the outgoing text match the source thread exactly.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Nothing is sent in your name without a human reading the exact final text; drafts and labels are proposals, not actions.
- Fyxer boundary ([Safety and privacy](../../safety-and-privacy.md), "The human send gate"): Fyxer drafts and labels but never sends email on your behalf; keep it that way in your own process, especially where money, deadlines, legal positions, or health data are touched.
- Least access for this job: the following are in scope — team report and reporting policy — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: the data owner approves which Spaces, threads, and recordings are in scope, and records the training opt-out setting.

## Capability basis

This skill rests on documented Fyxer capability, not on assumed features: [Capabilities](../../capabilities.md) ("Email: labels first, drafts second") documents incoming mail sorted into categories such as To respond, FYI, and Marketing, with reply drafts left in your drafts for your review — Fyxer states it does not send email on your behalf. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("The human send gate"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: exact credit cost of this run and plan gating for every sub-feature used here are NOT VERIFIED on this page — check fyxer.com/pricing and your account before relying on them.

## Limits and NOT VERIFIED

- Sub-processor list, certificate scope and dates, and deletion timelines are NOT VERIFIED here; verify in the Trust Center.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
