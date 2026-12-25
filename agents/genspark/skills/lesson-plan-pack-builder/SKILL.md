---
name: genspark-lesson-plan-pack-builder
description: Build lesson plan, slides, worksheet, and quiz from one objective. Use with Genspark via Super Agent or the named Genspark tool.
---

# Lesson plan pack builder — Genspark

[Genspark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

Build lesson plan, slides, worksheet, and quiz from one objective.

## Inputs

- objective
- class level

## Steps

1. Write the skill as a contract: inputs, steps, lesson pack, gate, and evidence.
2. Bound the sources it may use and what it must cite or flag as unknown.
3. Test it on an awkward case (missing data, conflicting sources) before trusting it.
4. Keep it narrow; a skill that does everything routes badly and reviews worse.
5. Review after ten uses or one bad failure, whichever comes first.

## Approval gate

A named reviewer approves the exact page, deck, post, or document and its audience before publishing. Commercial-use rights on Plus and Pro run through the stated benefit period; check the current terms.

## Evidence of completion

- The lesson pack exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the lesson pack were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final lesson pack are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

Worked example (invented data, real shape of the job): build lesson plan, slides, worksheet, and quiz from one objective.

- **Input:** objective and class level — concretely, material for the week of Thursday 21 May, one deadline that cannot move, and one topic Amara Haddad keeps getting wrong.
- **Run:** the run follows the steps above, beginning: write the skill as a contract: inputs, steps, lesson pack, gate, and evidence; the step that decides quality here is: bound the sources it may use and what it must cite or flag as unknown.
- **Output:** lesson pack for the case above, dated, with a source or source reference beside every figure and date, and the one ambiguous item flagged for Amara Haddad instead of guessed.
- **Human gate:** Amara Haddad approves the exact output — not a summary of it — before it is used.

## Failure modes and recovery

- **Summary that replaces understanding.** Symptom: the output is fluent enough to feel learned while the underlying method was never actually worked through. Recovery: include one worked problem per topic and check the learner can redo it unaided before calling the topic covered.
- **Wrong source level.** Symptom: material is pitched above or below the actual syllabus, so effort goes into the wrong depth. Recovery: anchor to the named syllabus, textbook, or teacher's material and flag anything beyond it as extension.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "test it on an awkward case (missing data, conflicting sources) before trusting it" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: objective.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Credit burn on a long run.** Symptom: a Super Agent job keeps regenerating volume instead of the agreed artefact and consumes the credit ceiling quietly. Recovery: require a checkpoint outline before the full run, state the credit ceiling in the brief, and stop a run that is producing volume rather than the artefact.

## Verification checklist

- [ ] The lesson pack exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the lesson pack were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final lesson pack are filed together so the run can be reproduced or audited.
- [ ] Every deadline and requirement in the output matches the school or course source it came from.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- The skill organises and explains; it does not submit work, sit assessments, or impersonate the learner anywhere.
- Genspark boundary ([Safety and privacy](../../safety-and-privacy.md), "Rules that prevent most harm"): approval gates for spending, sending in your name, booking, and account changes, plus least-privilege connections and no secrets in chat.
- Least access for this job: the following are in scope — objective and class level — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: A named reviewer approves the exact page, deck, post, or document and its audience before publishing.

## Capability basis

This skill rests on documented Genspark capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents Super Agent multi-step jobs of up to two hours that continue after the tab closes, with a per-project cloud computer in New mode. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Rules that prevent most harm"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: team pricing and credit allowances conflicted across official pages and are NOT VERIFIED here — in-product pricing wins over this page.

## Limits and NOT VERIFIED

- Generated sites, decks, and media can contain factual, visual, and licensing errors; review before anything public carries your name.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
