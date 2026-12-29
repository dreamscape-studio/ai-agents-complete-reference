---
name: hiring-pipeline-summary-skill
description: "Skill: hiring pipeline summary and next steps for OpenAI dots — summarising candidate stages and drafting next-step messages. Use when you need to perform repeatably as a named skill this work with an explicit approval gate and evidence."
---

# Skill: hiring pipeline summary and next steps — OpenAI dots

[OpenAI dots overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md) | [Pricing and limits](../../pricing-and-limits.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with OpenAI. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date (2026-12-25). Original writing under the repository MIT licence; no vendor text is copied.

## When to use

Use this to perform repeatably as a named skill summarising candidate stages and drafting next-step messages — with OpenAI dots, working through Activity View, the dot's cloud computer and browser, connected apps through plugins, Custom Rules, and auto-review. It fits when the inputs below are available and a named human owns the approval gate. Do not use it for emergencies or for decisions a qualified professional must make.

## Inputs

- pipeline source, stage definitions
- The surfaces allowed, named explicitly; everything not named is off-limits.
- Your approval-gate wording, budget or usage ceiling, and deadline with time zone.
- Where the evidence must be returned so you can check it in under a minute.

## Steps

1. Frame it in one message: goal (summarising candidate stages and drafting next-step messages), inputs (pipeline source, stage definitions), surfaces allowed (Activity View, the dot's cloud computer and browser, connected apps through plugins, Custom Rules, and auto-review), and the approval gate.
2. Start read-only or draft-only. Ask your dot to show its plan and the sources it will use before it changes anything.
3. Review the first small result against the source records, not against the summary. Correct errors in the same thread so the correction is on record.
4. Only after your explicit yes may it proceed past the gate (sending, spending, deleting, sharing, or granting new access). If any total, recipient, date, or term changes after your yes, it must ask again from scratch.
5. Close the loop: collect the evidence (stage summary with draft messages), record cost or usage, and write down what to do differently next run.

## Skill contract

- **Trigger:** you ask for summarising candidate stages and drafting next-step messages, or the named schedule fires.
- **Never:** sending, spending, deleting, sharing, or granting new access without your explicit yes; never invent missing inputs.
- **Always:** return stage summary with draft messages, name unknowns, and record corrections.

## Approval gate

Stop and ask for an explicit yes before sending, spending, deleting, sharing, or granting new access. The yes must quote the exact total, recipient, date, or term involved. Silence, a previous yes, or a yes to a different version is not approval. Anything that changes after approval restarts the gate.

## Evidence of done

- stage summary with draft messages
- A short log: what was done, what it cost or consumed, what remains open, and what was corrected.
- Unknowns named as unknown, never filled in by guessing.

## Limits and NOT VERIFIED

- candidate messages need human approval
- Documented capability is a vendor claim checked on 2026-12-25, not independently tested performance; test on low-stakes work first.
- Exact quotas, availability by plan, region, or rollout, and any behaviour not stated in [capabilities](../../capabilities.md) are NOT VERIFIED.
- Pricing basis: Plus/Pro/Business plan terms and the unpublished deeper-work allowance; confirm current terms in [pricing and limits](../../pricing-and-limits.md) before paying.

## Worked example

Illustrative run (values invented for this example). Lena asks OpenAI dots to handle summarising candidate stages and drafting next-step messages, supplying pipeline source, stage definitions. Concretely that means the source material named explicitly (documents, threads, data export dated 2027-01-22), the audience, and the decision the output must support. The agent works read-only/draft-only first and returns a structured draft/brief where every claim traces to a named source, open questions are listed separately, and anything sent or published waits for your approval. Mid-run, the step "Start read-only or draft-only. Ask your dot to show its plan and the sources it will use before it changes anything" is where Lena checks the first small result against the source before anything proceeds. Run as the named skill, the same inputs and gate apply every time, so runs are comparable. The run closes with stage summary with draft messages, plus a short log of what was done, what it cost or consumed, and what remains open.

## Failure modes and recovery

- **The named skill is invoked with missing inputs and fills the gaps by guessing.** Recovery: stop at the missing input, name it, and resume only when it is supplied — invented inputs invalidate the evidence. Then re-check the promised evidence (stage summary with draft messages) before closing the run.
- **A figure or quote is carried from an old version of the source after the source changed.** Recovery: re-pull from the current source, mark the changed lines, and note the version/date used. Record the correction against this skill's inputs (pipeline source, stage definitions) so the next run starts clean.
- **The draft states a commitment (date, price, scope) that was only discussed, not agreed.** Recovery: downgrade it to 'proposed', cite who said what, and keep it out of anything external until agreed. Re-run only the affected part of summarising candidate stages and drafting next-step messages, not the whole task, and compare against the first result.
- **Feedback is applied to the wrong version, so corrections vanish in the next draft.** Recovery: work from one named current version, log each correction against it, and diff before sending. Note it in the run log beside stage summary with draft messages, with the date it was caught.
- **Known limit bites: Candidate messages need human approval.** Recovery: treat it as a stop condition for this run, verify against the source named above, and record how it was handled so the next run starts from fact.

## Verification checklist

- [ ] The evidence returned is exactly what this skill promises — stage summary with draft messages — checked against the source records, not the agent's summary.
- [ ] Spot-check three claims against their sources; each must match exactly, including numbers and dates.
- [ ] Open questions and assumptions are listed, not buried in confident prose.
- [ ] Each of the 5 steps above either produced its stated result or is named as blocked with the reason; no step was silently skipped.
- [ ] Unknowns are listed as unknown/NOT VERIFIED, and anything that changed after approval was re-approved from scratch.

## Safety boundaries

- Customer/colleague personal data and confidential figures stay within the named audience; widening distribution is a separate approval (in this skill: pipeline source, stage definitions).
- Nothing is sent, published or filed externally from a draft you have not approved in its final form — applied here to summarising candidate stages and drafting next-step messages.
- Approval gate for this skill: stop and ask before anything irreversible or outward-facing in summarising candidate stages and drafting next-step messages; a previous yes does not cover a changed amount, recipient, date or scope.

## Documented-capability tie

This skill rests on documented OpenAI dots capability: the dot's cloud computer and browser, delegation to ChatGPT Work/Codex tasks, and connected apps through plugins (see [capabilities](../../capabilities.md)). Its safety posture follows the documented control stack in [safety and privacy](../../safety-and-privacy.md): review in Activity, Custom Rules, auto-review, and never pasting passwords or codes into the conversation (secure sign-in fills saved passwords without exposing them to the model). Anything beyond that documented basis for this skill — in particular exact quotas, the unpublished deeper-work allowance, plan/region rollout and any behaviour not stated in [capabilities](../../capabilities.md) — is NOT VERIFIED; test on low-stakes work first and let the official source win on conflict.

## Related

- [OpenAI dots overview](../../README.md)
- [Skills index](../README.md)
- [Capabilities](../../capabilities.md) · [Safety and privacy](../../safety-and-privacy.md) · [Sources](../../sources.md)
