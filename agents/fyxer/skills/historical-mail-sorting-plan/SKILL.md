---
name: fyxer-historical-mail-sorting-plan
description: Plan historical sorting volume, credit cost, and label review so back mail becomes searchable context. Use with Fyxer via the Fyxer hub, Slack, Teams, or email.
---

# Historical mail sorting plan — Fyxer

[Fyxer reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Plan historical sorting volume, credit cost, and label review so back mail becomes searchable context.

## Inputs

- back-mail volume
- credit budget

## Steps

1. Write the skill as a contract: inputs, steps, historical sorting plan, gate, and evidence.
2. Bound the sources it may use and what it must cite or flag as unknown.
3. Test it on an awkward case (missing data, conflicting sources) before trusting it.
4. Keep it narrow; a skill that does everything routes badly and reviews worse.
5. Review after ten uses or one bad failure, whichever comes first.

## Approval gate

The seat owner approves the credit budget in advance using the dated credit table in pricing-and-limits.md (sorting 0.2 per email, recording 1 per minute, chat 20 per message, Flow run 5). Re-check the balance after the first run, not at month end.

## Evidence of completion

- The historical sorting plan exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the historical sorting plan were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final historical sorting plan are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

Invented example, using this skill exactly as written — plan historical sorting volume, credit cost, and label review so back mail becomes searchable context:

- **Input:** back-mail volume and credit budget — concretely, a thread from David Chen at Copperline Media received Thursday 21 May, containing one direct question, one implied deadline, and one attachment.
- **Run:** the run follows the steps above, beginning: write the skill as a contract: inputs, steps, historical sorting plan, gate, and evidence; the step that decides quality here is: keep it narrow; a skill that does everything routes badly and reviews worse.
- **Output:** historical sorting plan for the case above, dated, with a source or source reference beside every figure and date, and the one ambiguous item flagged for David Chen instead of guessed.
- **Human gate:** nothing leaves this run until David Chen has checked the output against the source material named under Input.

## Failure modes and recovery

- **Confident draft, wrong commitment.** Symptom: the drafted reply sounds fluent but promises a date, price, or scope that the source thread never agreed. Recovery: check every commitment in the draft against the source thread before sending; delete or soften anything you cannot point to.
- **Right message, wrong audience.** Symptom: a reply is addressed to the whole thread, or a shared channel, when part of it was meant for one person. Recovery: confirm recipients and channel against the original thread, and split private content into a separate message.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "test it on an awkward case (missing data, conflicting sources) before trusting it" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: back-mail volume.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Draft trusted because it sounds like you.** Symptom: tone-matching makes a wrong promise read confidently, so the draft is sent after a skim. Recovery: review drafts for factual commitments — names, numbers, dates, attachments — not for tone, and send only what you could defend from the source thread.

## Verification checklist

- [ ] The historical sorting plan exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the historical sorting plan were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final historical sorting plan are filed together so the run can be reproduced or audited.
- [ ] Recipient, subject or channel, and every date and number in the outgoing text match the source thread exactly.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Nothing is sent in your name without a human reading the exact final text; drafts and labels are proposals, not actions.
- Fyxer boundary ([Safety and privacy](../../safety-and-privacy.md), "The human send gate"): Fyxer drafts and labels but never sends email on your behalf; keep it that way in your own process, especially where money, deadlines, legal positions, or health data are touched.
- Least access for this job: the following are in scope — back-mail volume and credit budget — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: the seat owner approves the credit budget in advance using the dated credit table in pricing-and-limits.md (sorting 0.2 per email, recording 1 per minute, chat 20 per message, Flow run 5).

## Capability basis

This skill rests on documented Fyxer capability, not on assumed features: [Capabilities](../../capabilities.md) ("Email: labels first, drafts second") documents incoming mail sorted into categories such as To respond, FYI, and Marketing, with reply drafts left in your drafts for your review — Fyxer states it does not send email on your behalf. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("The human send gate"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: exact credit cost of this run and plan gating for every sub-feature used here are NOT VERIFIED on this page — check fyxer.com/pricing and your account before relying on them.

## Limits and NOT VERIFIED

- Credit prices and plan allowances are the 2026-12-25 snapshot; launch offers expire and pooled Team credits can be drained by one heavy user.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
