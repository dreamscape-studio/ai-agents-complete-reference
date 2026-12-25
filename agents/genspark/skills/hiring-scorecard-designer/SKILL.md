---
name: genspark-hiring-scorecard-designer
description: Design a hiring scorecard and interview briefs from a job specification. Use with Genspark via Super Agent or the named Genspark tool.
---

# Hiring scorecard designer — Genspark

[Genspark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

Design a hiring scorecard and interview briefs from a job specification.

## Inputs

- job specification
- panel list

## Steps

1. Start from a prompt that already worked twice; do not skill-ify a guess.
2. Name the skill for its outcome so it is found at the moment of need.
3. Specify the scorecard pack format precisely enough that two runs are comparable.
4. Add the stop conditions: when to ask, when to refuse, when to hand back.
5. Share it only with the audience whose data and permissions it assumes.

## Approval gate

The workspace owner approves who receives the deliverable and whether they get an editable file, a view link, or an export. Check GenTeam membership before sharing client work.

## Evidence of completion

- The scorecard pack exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the scorecard pack were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final scorecard pack are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

Invented example, using this skill exactly as written — design a hiring scorecard and interview briefs from a job specification:

- **Input:** job specification and panel list — concretely, one role at Mossfield School with eight applicants and a shortlist decision due Tuesday 14 April.
- **Run:** the run follows the steps above, beginning: start from a prompt that already worked twice; do not skill-ify a guess; the step that decides quality here is: specify the scorecard pack format precisely enough that two runs are comparable.
- **Output:** scorecard pack, covering the case above, with Jonas Weber named as owner of the next action and anything unresolved listed as an open question rather than smoothed over.
- **Human gate:** nothing leaves this run until Jonas Weber has checked the output against the source material named under Input.

## Failure modes and recovery

- **Screening on proxies, not criteria.** Symptom: candidates are ranked by signals that were never agreed criteria — school, gaps, phrasing — instead of the stated requirements. Recovery: score only against the written criteria, show the evidence per criterion, and drop any signal you cannot justify to the candidate.
- **Confidential candidate data spread widely.** Symptom: CVs and notes end up in shared spaces or threads beyond the people deciding. Recovery: keep candidate material in the named hiring space with named viewers, and delete or archive it on the stated retention schedule.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "specify the scorecard pack format precisely enough that two runs are comparable" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: job specification.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Credit burn on a long run.** Symptom: a Super Agent job keeps regenerating volume instead of the agreed artefact and consumes the credit ceiling quietly. Recovery: require a checkpoint outline before the full run, state the credit ceiling in the brief, and stop a run that is producing volume rather than the artefact.

## Verification checklist

- [ ] The scorecard pack exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the scorecard pack were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final scorecard pack are filed together so the run can be reproduced or audited.
- [ ] Each shortlisted or rejected candidate has criterion-by-criterion evidence a second reviewer can re-check.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- No rejection, offer, or interview commitment is sent from this skill; a named human decides and communicates every outcome.
- Genspark boundary ([Safety and privacy](../../safety-and-privacy.md), "Rules that prevent most harm"): approval gates for spending, sending in your name, booking, and account changes, plus least-privilege connections and no secrets in chat.
- Least access for this job: the following are in scope — job specification and panel list — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: the workspace owner approves who receives the deliverable and whether they get an editable file, a view link, or an export.

## Capability basis

This skill rests on documented Genspark capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents Super Agent multi-step jobs of up to two hours that continue after the tab closes, with a per-project cloud computer in New mode. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Rules that prevent most harm"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: team pricing and credit allowances conflicted across official pages and are NOT VERIFIED here — in-product pricing wins over this page.

## Limits and NOT VERIFIED

- GenTeam permission granularity per artefact is NOT VERIFIED here; test with a non-sensitive deliverable first.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
