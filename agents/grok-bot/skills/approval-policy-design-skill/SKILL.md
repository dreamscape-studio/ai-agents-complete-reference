---
name: grok-bot-approval-policy-design-skill
description: "Design approval policy by action risk: allow once, allow always, deny. Use with Grok Bot via the named Bot."
---

# Approval policy design skill — Grok Bot

[Grok Bot reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Design approval policy by action risk: allow once, allow always, deny.

## Inputs

- action types
- risk appetite

## Steps

1. Start from a prompt that already worked twice; do not skill-ify a guess.
2. Name the skill for its outcome so it is found at the moment of need.
3. Specify the approval policy document format precisely enough that two runs are comparable.
4. Add the stop conditions: when to ask, when to refuse, when to hand back.
5. Share it only with the audience whose data and permissions it assumes.

## Approval gate

Approve the exact message and recipient at the approval prompt. Prefer allow-once over allow-always for anything external; review every allow-always grant on a schedule.

## Evidence of completion

- The approval policy document exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the approval policy document were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final approval policy document are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

Worked example (invented data, real shape of the job): design approval policy by action risk: allow once, allow always, deny.

- **Input:** action types and risk appetite — concretely, an access list for Harbour Legal as of Wednesday 6 May, naming nine people, one of whom left last month.
- **Run:** the run follows the steps above, beginning: start from a prompt that already worked twice; do not skill-ify a guess; the step that decides quality here is: share it only with the audience whose data and permissions it assumes.
- **Output:** approval policy document, dealing with the input material item by item and naming the single item that could not be verified explicitly at the end.
- **Human gate:** nothing leaves this run until Priya Nair has checked the output against the source material named under Input.

## Failure modes and recovery

- **Stale access nobody revoked.** Symptom: a person or tool that no longer needs access still has it, because removal depended on someone remembering. Recovery: diff the current access list against the intended one, revoke the difference, and re-check after revoking rather than trusting the click.
- **Scope in words, not in fact.** Symptom: a boundary described in instructions is treated as isolation, while the underlying account, files, or sign-ins are still shared. Recovery: verify the boundary in the product's own settings and sharing lists; where the product cannot enforce it, say so plainly.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "specify the approval policy document format precisely enough that two runs are comparable" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: action types.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Allow-always creep.** Symptom: a narrow approval is granted as 'allow always' for convenience and later covers a materially different action on the shared computer. Recovery: keep sending, spending, booking, deleting, and account changes on allow once; review standing approvals on a schedule and revoke any you cannot justify.

## Verification checklist

- [ ] The approval policy document exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the approval policy document were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final approval policy document are filed together so the run can be reproduced or audited.
- [ ] The final access, membership, or settings list is read back from the product itself and matches the intended list name by name.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Passwords, one-time codes, and recovery keys never enter a chat, brief, or shared file; sign-in steps that need the human stay with the human.
- Grok Bot boundary ([Safety and privacy](../../safety-and-privacy.md), "The trust boundary"): anything connected — email, calendar, messages, payments, files, saved logins — becomes part of the agent's working surface, so broad access is a decision with consequences, not a setup checkbox.
- Least access for this job: the following are in scope — action types and risk appetite — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: approve the exact message and recipient at the approval prompt.

## Capability basis

This skill rests on documented Grok Bot capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents approval requests and Auto-review for risky actions — allow once, allow always, or deny. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("The trust boundary"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: model selection per Bot task and the country availability list are NOT VERIFIED here — check the product before planning around them.

## Limits and NOT VERIFIED

- Approval and Auto-review behaviour per action type is documented in general terms; exact coverage of every connector action is NOT VERIFIED here.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
