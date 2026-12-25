---
name: genspark-document-redline-summariser
description: Summarise document redlines by impact, owner, and decision needed. Use with Genspark via Super Agent or the named Genspark tool.
---

# Document redline summariser — Genspark

[Genspark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

Summarise document redlines by impact, owner, and decision needed.

## Inputs

- redlined document
- parties

## Steps

1. Start from a prompt that already worked twice; do not skill-ify a guess.
2. Name the skill for its outcome so it is found at the moment of need.
3. Specify the redline summary document format precisely enough that two runs are comparable.
4. Add the stop conditions: when to ask, when to refuse, when to hand back.
5. Share it only with the audience whose data and permissions it assumes.

## Approval gate

The workspace owner approves who receives the deliverable and whether they get an editable file, a view link, or an export. Check GenTeam membership before sharing client work.

## Evidence of completion

- The redline summary document exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the redline summary document were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final redline summary document are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

Worked example (invented data, real shape of the job): summarise document redlines by impact, owner, and decision needed.

- **Input:** redlined document and parties — concretely, a question from David Chen with a decision due Wednesday 6 May, four sources already trusted, and one widely repeated claim nobody has checked.
- **Run:** the run follows the steps above, beginning: start from a prompt that already worked twice; do not skill-ify a guess; the step that decides quality here is: specify the redline summary document format precisely enough that two runs are comparable.
- **Output:** redline summary document, covering the case above, with David Chen named as owner of the next action and anything unresolved listed as an open question rather than smoothed over.
- **Human gate:** nothing leaves this run until David Chen has checked the output against the source material named under Input.

## Failure modes and recovery

- **Plausible claim, invented source.** Symptom: a load-bearing statement carries a citation that does not open, or opens to a page that does not say it. Recovery: open every load-bearing citation yourself; rewrite unsupported claims as opinion or delete them, never leave the citation as decoration.
- **Findings and recommendations blurred.** Symptom: the output mixes what sources say with what the agent thinks you should do, so neither can be challenged cleanly. Recovery: separate evidence from recommendation in distinct sections and label judgement calls as judgement calls.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "specify the redline summary document format precisely enough that two runs are comparable" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: redlined document.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Credit burn on a long run.** Symptom: a Super Agent job keeps regenerating volume instead of the agreed artefact and consumes the credit ceiling quietly. Recovery: require a checkpoint outline before the full run, state the credit ceiling in the brief, and stop a run that is producing volume rather than the artefact.

## Verification checklist

- [ ] The redline summary document exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the redline summary document were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final redline summary document are filed together so the run can be reproduced or audited.
- [ ] The three claims the decision depends on each open to a dated source that actually supports them.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Material you supplied stays separate from material retrieved from the web, and confidential inputs are never pasted into external tools or shared links.
- Genspark boundary ([Safety and privacy](../../safety-and-privacy.md), "Rules that prevent most harm"): approval gates for spending, sending in your name, booking, and account changes, plus least-privilege connections and no secrets in chat.
- Least access for this job: the following are in scope — redlined document and parties — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: the workspace owner approves who receives the deliverable and whether they get an editable file, a view link, or an export.

## Capability basis

This skill rests on documented Genspark capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents Super Agent multi-step jobs of up to two hours that continue after the tab closes, with a per-project cloud computer in New mode. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Rules that prevent most harm"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: team pricing and credit allowances conflicted across official pages and are NOT VERIFIED here — in-product pricing wins over this page.

## Limits and NOT VERIFIED

- GenTeam permission granularity per artefact is NOT VERIFIED here; test with a non-sensitive deliverable first.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
