---
name: fyxer-flow-destination-locking
description: Lock each Flow to one approved destination and audience, with a test post before it goes live. Use with Fyxer via the Fyxer hub, Slack, Teams, or email.
---

# Flow destination locking — Fyxer

[Fyxer reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Fyxer drafts and labels; a human reviews and sends every email. Verify plan features, credits, and prices at fyxer.com/pricing before relying on them.

## When to use

Lock each Flow to one approved destination and audience, with a test post before it goes live.

## Inputs

- Flow list
- channel audiences

## Steps

1. Start from a prompt that already worked twice; do not skill-ify a guess.
2. Name the skill for its outcome so it is found at the moment of need.
3. Specify the destination lock register format precisely enough that two runs are comparable.
4. Add the stop conditions: when to ask, when to refuse, when to hand back.
5. Share it only with the audience whose data and permissions it assumes.

## Approval gate

Nothing leaves the team until a named reviewer approves the exact text and audience. Chat answers and Flow output are retrieval, not truth; open the source thread first.

## Evidence of completion

- The destination lock register exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the destination lock register were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final destination lock register are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

Worked example (invented data, real shape of the job): lock each Flow to one approved destination and audience, with a test post before it goes live.

- **Input:** flow list and channel audiences — concretely, a small job against a test copy of the Northwind Traders setup, with one known-good example to match and a rollback note written before starting.
- **Run:** the run follows the steps above, beginning: start from a prompt that already worked twice; do not skill-ify a guess; the step that decides quality here is: specify the destination lock register format precisely enough that two runs are comparable.
- **Output:** destination lock register, dealing with the input material item by item and naming the single item that could not be verified explicitly at the end.
- **Human gate:** nothing leaves this run until Tom Okafor has checked the output against the source material named under Input.

## Failure modes and recovery

- **Works on the demo, breaks on real data.** Symptom: the happy path passes while empty, duplicate, or malformed real inputs crash or corrupt the result. Recovery: run the known-good example plus one empty and one malformed case, and keep the rollback path tested, not theoretical.
- **Broad permission granted for a narrow job.** Symptom: a connector, terminal, or automation ends up able to read or change far more than this task needs. Recovery: scope access to the named folders, accounts, and actions, and revoke or narrow it when the job ends.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "specify the destination lock register format precisely enough that two runs are comparable" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: flow list.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Draft trusted because it sounds like you.** Symptom: tone-matching makes a wrong promise read confidently, so the draft is sent after a skim. Recovery: review drafts for factual commitments — names, numbers, dates, attachments — not for tone, and send only what you could defend from the source thread.

## Verification checklist

- [ ] The destination lock register exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the destination lock register were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final destination lock register are filed together so the run can be reproduced or audited.
- [ ] The result is reproduced from the recorded inputs and instruction, and the test cases — including the failing ones — are shown, not summarised away.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- No production system, live account, or irreversible command is touched from this skill without a separate explicit approval naming the exact action.
- Fyxer boundary ([Safety and privacy](../../safety-and-privacy.md), "The human send gate"): Fyxer drafts and labels but never sends email on your behalf; keep it that way in your own process, especially where money, deadlines, legal positions, or health data are touched.
- Least access for this job: the following are in scope — flow list and channel audiences — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: nothing leaves the team until a named reviewer approves the exact text and audience.

## Capability basis

This skill rests on documented Fyxer capability, not on assumed features: [Capabilities](../../capabilities.md) ("Spaces and Flows") documents a Space gathering one client, deal, or project's mail and meetings, and Flows running recurring plain-language routines on a schedule or trigger. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("The human send gate"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: exact credit cost of this run and plan gating for every sub-feature used here are NOT VERIFIED on this page — check fyxer.com/pricing and your account before relying on them.

## Limits and NOT VERIFIED

- Chat answers can omit or misattribute context across Spaces; citations must be opened, not trusted from the summary.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
