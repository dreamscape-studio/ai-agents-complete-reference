---
name: grok-bot-customer-support-drafting-skill
description: Draft support replies grounded in help docs with escalation rules. Use with Grok Bot via the named Bot.
---

# Customer support drafting skill — Grok Bot

[Grok Bot reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Draft support replies grounded in help docs with escalation rules.

## Inputs

- help docs
- ticket queue

## Steps

1. Start from a prompt that already worked twice; do not skill-ify a guess.
2. Name the skill for its outcome so it is found at the moment of need.
3. Specify the support draft queue format precisely enough that two runs are comparable.
4. Add the stop conditions: when to ask, when to refuse, when to hand back.
5. Share it only with the audience whose data and permissions it assumes.

## Approval gate

Approve the exact message and recipient at the approval prompt. Prefer allow-once over allow-always for anything external; review every allow-always grant on a schedule.

## Evidence of completion

- The support draft queue exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the support draft queue were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final support draft queue are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

Invented example, using this skill exactly as written — draft support replies grounded in help docs with escalation rules:

- **Input:** help docs and ticket queue — concretely, a thread from Priya Nair at Fernwood Clinic received Wednesday 6 May, containing one direct question, one implied deadline, and one attachment.
- **Run:** the run follows the steps above, beginning: start from a prompt that already worked twice; do not skill-ify a guess; the step that decides quality here is: name the skill for its outcome so it is found at the moment of need.
- **Output:** support draft queue, covering the case above, with Priya Nair named as owner of the next action and anything unresolved listed as an open question rather than smoothed over.
- **Human gate:** nothing leaves this run until Priya Nair has checked the output against the source material named under Input.

## Failure modes and recovery

- **Confident draft, wrong commitment.** Symptom: the drafted reply sounds fluent but promises a date, price, or scope that the source thread never agreed. Recovery: check every commitment in the draft against the source thread before sending; delete or soften anything you cannot point to.
- **Right message, wrong audience.** Symptom: a reply is addressed to the whole thread, or a shared channel, when part of it was meant for one person. Recovery: confirm recipients and channel against the original thread, and split private content into a separate message.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "specify the support draft queue format precisely enough that two runs are comparable" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: help docs.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Allow-always creep.** Symptom: a narrow approval is granted as 'allow always' for convenience and later covers a materially different action on the shared computer. Recovery: keep sending, spending, booking, deleting, and account changes on allow once; review standing approvals on a schedule and revoke any you cannot justify.

## Verification checklist

- [ ] The support draft queue exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the support draft queue were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final support draft queue are filed together so the run can be reproduced or audited.
- [ ] Recipient, subject or channel, and every date and number in the outgoing text match the source thread exactly.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Nothing is sent in your name without a human reading the exact final text; drafts and labels are proposals, not actions.
- Grok Bot boundary ([Safety and privacy](../../safety-and-privacy.md), "Rules that prevent most harm"): approval gates for sending, spending, booking, deleting, and account changes, remembering that separate Bots are not a security boundary because they share one computer.
- Least access for this job: the following are in scope — help docs and ticket queue — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: approve the exact message and recipient at the approval prompt.

## Capability basis

This skill rests on documented Grok Bot capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents named Bots working from one persistent shared cloud computer, with approval prompts and a shared weekly usage pool. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Rules that prevent most harm"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: model selection per Bot task and the country availability list are NOT VERIFIED here — check the product before planning around them.

## Limits and NOT VERIFIED

- Approval and Auto-review behaviour per action type is documented in general terms; exact coverage of every connector action is NOT VERIFIED here.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
