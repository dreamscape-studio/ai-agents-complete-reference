---
name: fyxer-deep-research-scoping
description: Scope a deep research ask with date window, source quality bar, and facts-estimates-unknowns separation. Use with Fyxer via the Fyxer hub, Slack, Teams, or email.
---

# Deep research scoping — Fyxer

[Fyxer reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Scope a deep research ask with date window, source quality bar, and facts-estimates-unknowns separation.

## Inputs

- research question
- date window

## Steps

1. Start from a prompt that already worked twice; do not skill-ify a guess.
2. Name the skill for its outcome so it is found at the moment of need.
3. Specify the scoped research brief format precisely enough that two runs are comparable.
4. Add the stop conditions: when to ask, when to refuse, when to hand back.
5. Share it only with the audience whose data and permissions it assumes.

## Approval gate

The seat owner approves the credit budget in advance using the dated credit table in pricing-and-limits.md (sorting 0.2 per email, recording 1 per minute, chat 20 per message, Flow run 5). Re-check the balance after the first run, not at month end.

## Evidence of completion

- The scoped research brief exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the scoped research brief were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final scoped research brief are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

Worked example (invented data, real shape of the job): scope a deep research ask with date window, source quality bar, and facts-estimates-unknowns separation.

- **Input:** research question and date window — concretely, a question from Jonas Weber with a decision due Monday 7 September, four sources already trusted, and one widely repeated claim nobody has checked.
- **Run:** the run follows the steps above, beginning: start from a prompt that already worked twice; do not skill-ify a guess; the step that decides quality here is: specify the scoped research brief format precisely enough that two runs are comparable.
- **Output:** scoped research brief, covering the case above, with Jonas Weber named as owner of the next action and anything unresolved listed as an open question rather than smoothed over.
- **Human gate:** Jonas Weber approves the exact output — not a summary of it — before it is used.

## Failure modes and recovery

- **Plausible claim, invented source.** Symptom: a load-bearing statement carries a citation that does not open, or opens to a page that does not say it. Recovery: open every load-bearing citation yourself; rewrite unsupported claims as opinion or delete them, never leave the citation as decoration.
- **Findings and recommendations blurred.** Symptom: the output mixes what sources say with what the agent thinks you should do, so neither can be challenged cleanly. Recovery: separate evidence from recommendation in distinct sections and label judgement calls as judgement calls.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "specify the scoped research brief format precisely enough that two runs are comparable" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: research question.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Draft trusted because it sounds like you.** Symptom: tone-matching makes a wrong promise read confidently, so the draft is sent after a skim. Recovery: review drafts for factual commitments — names, numbers, dates, attachments — not for tone, and send only what you could defend from the source thread.

## Verification checklist

- [ ] The scoped research brief exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the scoped research brief were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final scoped research brief are filed together so the run can be reproduced or audited.
- [ ] The three claims the decision depends on each open to a dated source that actually supports them.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Material you supplied stays separate from material retrieved from the web, and confidential inputs are never pasted into external tools or shared links.
- Fyxer boundary ([Safety and privacy](../../safety-and-privacy.md), "Training and data use — read carefully"): data is stated never to be sold and third-party providers cannot train on it, but Fyxer's own model training is opt-out and its help centre describes keeping copies of emails for 12 months — exact retention for recordings, transcripts, chat, and Spaces is NOT VERIFIED here.
- Least access for this job: the following are in scope — research question and date window — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: the seat owner approves the credit budget in advance using the dated credit table in pricing-and-limits.md (sorting 0.2 per email, recording 1 per minute, chat 20 per message, Flow run 5).

## Capability basis

This skill rests on documented Fyxer capability, not on assumed features: [Capabilities](../../capabilities.md) ("Chat, briefings, and profiles") documents asking Fyxer in its hub, Slack, Teams, or by email, backed by a personal profile built from your mail and writing. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Training and data use — read carefully"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: exact credit cost of this run and plan gating for every sub-feature used here are NOT VERIFIED on this page — check fyxer.com/pricing and your account before relying on them.

## Limits and NOT VERIFIED

- Credit prices and plan allowances are the 2026-12-25 snapshot; launch offers expire and pooled Team credits can be drained by one heavy user.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
