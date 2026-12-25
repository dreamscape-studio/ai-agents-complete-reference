---
name: genspark-image-brief-producer
description: Write image briefs and produce variants with brand and licensing checks. Use with Genspark via Super Agent or the named Genspark tool.
---

# Image brief producer — Genspark

[Genspark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

Write image briefs and produce variants with brand and licensing checks.

## Inputs

- image brief
- brand assets

## Steps

1. State the trigger: the situation where this skill should be invoked, and where it should not.
2. Give Super Agent or the named Genspark tool the inputs and the exact shape of the image production pack, with one good example if you have it.
3. Run it supervised on a real case and correct the instruction, not only the output.
4. Encode the approval gate and the never-do list inside the skill itself.
5. Version the skill: date, owner, and what changed, so regressions are traceable.

## Approval gate

A named reviewer approves the exact page, deck, post, or document and its audience before publishing. Commercial-use rights on Plus and Pro run through the stated benefit period; check the current terms.

## Evidence of completion

- The image production pack exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the image production pack were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final image production pack are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

One concrete run, with invented data, of the job above — write image briefs and produce variants with brand and licensing checks:

- **Input:** image brief and brand assets — concretely, a brief from Jonas Weber for Mossfield School, needed Monday 9 March, with one supplied logo file and no approved photography.
- **Run:** the run follows the steps above, beginning: give Super Agent or the named Genspark tool the inputs and the exact shape of the image production pack, with one good example if you have it; corrections are made to the instruction itself, not only the output, and the approval gate is encoded in the skill before it is trusted again.
- **Output:** image production pack, dealing with the input material item by item and naming the single item that could not be verified explicitly at the end.
- **Human gate:** nothing leaves this run until Jonas Weber has checked the output against the source material named under Input.

## Failure modes and recovery

- **Polished output, wrong facts.** Symptom: the artefact looks finished while a name, date, price, or claim inside it is wrong or invented. Recovery: proof the artefact as a document first — every word and number — before judging it as design.
- **Licence or likeness problem.** Symptom: generated or stock imagery carries unclear commercial rights, or a real person's likeness, into a public artefact. Recovery: record the source and licence of every asset, and keep unlicensed or likeness-bearing material out of anything public.
- **Fixing the output, not the instruction.** Symptom: each run is hand-corrected in the same place because the underlying instruction was never updated. Recovery: record every correction as an instruction or scope change, version it with date and owner, and re-run to prove the fix.
- **Stale or wrong input: image brief.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Credit burn on a long run.** Symptom: a Super Agent job keeps regenerating volume instead of the agreed artefact and consumes the credit ceiling quietly. Recovery: require a checkpoint outline before the full run, state the credit ceiling in the brief, and stop a run that is producing volume rather than the artefact.

## Verification checklist

- [ ] The image production pack exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the image production pack were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final image production pack are filed together so the run can be reproduced or audited.
- [ ] The exported file opens outside the tool, at the size the real audience will see, with text legible and nothing cropped.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Nothing is published, posted, or sent to the audience from inside this skill; a named human approves the exact artefact and its audience first.
- Genspark boundary ([Safety and privacy](../../safety-and-privacy.md), "Rules that prevent most harm"): approval gates for spending, sending in your name, booking, and account changes, plus least-privilege connections and no secrets in chat.
- Least access for this job: the following are in scope — image brief and brand assets — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: A named reviewer approves the exact page, deck, post, or document and its audience before publishing.

## Capability basis

This skill rests on documented Genspark capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents AI Image, AI Video, Genspark Code, the Desktop Super App, and the AI Browser as documented surfaces for building artefacts. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Rules that prevent most harm"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: team pricing and credit allowances conflicted across official pages and are NOT VERIFIED here — in-product pricing wins over this page.

## Limits and NOT VERIFIED

- Generated sites, decks, and media can contain factual, visual, and licensing errors; review before anything public carries your name.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
