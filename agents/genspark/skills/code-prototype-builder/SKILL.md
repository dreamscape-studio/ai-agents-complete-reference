---
name: genspark-code-prototype-builder
description: Build a runnable code prototype with README, setup steps, and known limits. Use with Genspark via Super Agent or the named Genspark tool.
---

# Code prototype builder — Genspark

[Genspark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

Build a runnable code prototype with README, setup steps, and known limits.

## Inputs

- prototype spec
- stack choice

## Steps

1. Write the skill as a contract: inputs, steps, prototype pack, gate, and evidence.
2. Bound the sources it may use and what it must cite or flag as unknown.
3. Test it on an awkward case (missing data, conflicting sources) before trusting it.
4. Keep it narrow; a skill that does everything routes badly and reviews worse.
5. Review after ten uses or one bad failure, whichever comes first.

## Approval gate

A named reviewer approves the exact page, deck, post, or document and its audience before publishing. Commercial-use rights on Plus and Pro run through the stated benefit period; check the current terms.

## Evidence of completion

- The prototype pack exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the prototype pack were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final prototype pack are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

Worked example (invented data, real shape of the job): build a runnable code prototype with README, setup steps, and known limits.

- **Input:** prototype spec and stack choice — concretely, a small job against a test copy of the Mossfield School setup, with one known-good example to match and a rollback note written before starting.
- **Run:** the run follows the steps above, beginning: write the skill as a contract: inputs, steps, prototype pack, gate, and evidence; the step that decides quality here is: test it on an awkward case (missing data, conflicting sources) before trusting it.
- **Output:** prototype pack for the case above, dated, with a source or source reference beside every figure and date, and the one ambiguous item flagged for Ben Hartley instead of guessed.
- **Human gate:** nothing leaves this run until Ben Hartley has checked the output against the source material named under Input.

## Failure modes and recovery

- **Works on the demo, breaks on real data.** Symptom: the happy path passes while empty, duplicate, or malformed real inputs crash or corrupt the result. Recovery: run the known-good example plus one empty and one malformed case, and keep the rollback path tested, not theoretical.
- **Broad permission granted for a narrow job.** Symptom: a connector, terminal, or automation ends up able to read or change far more than this task needs. Recovery: scope access to the named folders, accounts, and actions, and revoke or narrow it when the job ends.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "test it on an awkward case (missing data, conflicting sources) before trusting it" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: prototype spec.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Credit burn on a long run.** Symptom: a Super Agent job keeps regenerating volume instead of the agreed artefact and consumes the credit ceiling quietly. Recovery: require a checkpoint outline before the full run, state the credit ceiling in the brief, and stop a run that is producing volume rather than the artefact.

## Verification checklist

- [ ] The prototype pack exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the prototype pack were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final prototype pack are filed together so the run can be reproduced or audited.
- [ ] The result is reproduced from the recorded inputs and instruction, and the test cases — including the failing ones — are shown, not summarised away.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- No production system, live account, or irreversible command is touched from this skill without a separate explicit approval naming the exact action.
- Genspark boundary ([Safety and privacy](../../safety-and-privacy.md), "The trust boundary"): anything connected — email, calendar, messages, payments, files, saved logins — becomes part of the agent's working surface, so broad access is a decision with consequences, not a setup checkbox.
- Least access for this job: the following are in scope — prototype spec and stack choice — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: A named reviewer approves the exact page, deck, post, or document and its audience before publishing.

## Capability basis

This skill rests on documented Genspark capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents AI Image, AI Video, Genspark Code, the Desktop Super App, and the AI Browser as documented surfaces for building artefacts. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("The trust boundary"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: team pricing and credit allowances conflicted across official pages and are NOT VERIFIED here — in-product pricing wins over this page.

## Limits and NOT VERIFIED

- Generated sites, decks, and media can contain factual, visual, and licensing errors; review before anything public carries your name.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
