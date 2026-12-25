---
name: genspark-interview-brief-pack-builder
description: Build interview briefs with candidate summary, questions, and scoring sheet. Use with Genspark via Super Agent or the named Genspark tool.
---

# Interview brief pack builder — Genspark

[Genspark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

Build interview briefs with candidate summary, questions, and scoring sheet.

## Inputs

- candidate list
- role brief

## Steps

1. Write the skill as a contract: inputs, steps, interview brief pack, gate, and evidence.
2. Bound the sources it may use and what it must cite or flag as unknown.
3. Test it on an awkward case (missing data, conflicting sources) before trusting it.
4. Keep it narrow; a skill that does everything routes badly and reviews worse.
5. Review after ten uses or one bad failure, whichever comes first.

## Approval gate

The workspace owner approves who receives the deliverable and whether they get an editable file, a view link, or an export. Check GenTeam membership before sharing client work.

## Evidence of completion

- The interview brief pack exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the interview brief pack were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final interview brief pack are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

One concrete run, with invented data, of the job above — build interview briefs with candidate summary, questions, and scoring sheet:

- **Input:** candidate list and role brief — concretely, a 30-minute call with Marcus Webb at Fernwood Clinic on Friday 12 June, with two decisions expected and one sensitive topic on the agenda.
- **Run:** the run follows the steps above, beginning: write the skill as a contract: inputs, steps, interview brief pack, gate, and evidence; the step that decides quality here is: test it on an awkward case (missing data, conflicting sources) before trusting it.
- **Output:** interview brief pack for the case above, dated, with a source or source reference beside every figure and date, and the one ambiguous item flagged for Marcus Webb instead of guessed.
- **Human gate:** nothing leaves this run until Marcus Webb has checked the output against the source material named under Input.

## Failure modes and recovery

- **Consent assumed, not obtained.** Symptom: a participant who never agreed to recording or note-taking discovers it from the summary afterwards. Recovery: notify before the call, honour a decline or removal request immediately and without debate, and record the preference for next time.
- **Action items without owners.** Symptom: the summary lists tasks as 'the team will…' with no named owner or date, so nothing actually moves. Recovery: rewrite every action as owner + verb + date, and send the list back for correction where an owner is guessed.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "test it on an awkward case (missing data, conflicting sources) before trusting it" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: candidate list.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Credit burn on a long run.** Symptom: a Super Agent job keeps regenerating volume instead of the agreed artefact and consumes the credit ceiling quietly. Recovery: require a checkpoint outline before the full run, state the credit ceiling in the brief, and stop a run that is producing volume rather than the artefact.

## Verification checklist

- [ ] The interview brief pack exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the interview brief pack were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final interview brief pack are filed together so the run can be reproduced or audited.
- [ ] Each decision and action in the output can be pointed to in the recording or transcript at a named moment.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Recordings, transcripts, and summaries stay private to the named participants until a human deliberately shares them; sensitive agenda items are excluded from shared versions.
- Genspark boundary ([Safety and privacy](../../safety-and-privacy.md), "Rules that prevent most harm"): approval gates for spending, sending in your name, booking, and account changes, plus least-privilege connections and no secrets in chat.
- Least access for this job: the following are in scope — candidate list and role brief — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: the workspace owner approves who receives the deliverable and whether they get an editable file, a view link, or an export.

## Capability basis

This skill rests on documented Genspark capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents Super Agent multi-step jobs of up to two hours that continue after the tab closes, with a per-project cloud computer in New mode. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Rules that prevent most harm"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: team pricing and credit allowances conflicted across official pages and are NOT VERIFIED here — in-product pricing wins over this page.

## Limits and NOT VERIFIED

- GenTeam permission granularity per artefact is NOT VERIFIED here; test with a non-sensitive deliverable first.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
