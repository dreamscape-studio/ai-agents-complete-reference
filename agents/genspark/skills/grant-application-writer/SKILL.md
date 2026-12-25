---
name: genspark-grant-application-writer
description: Draft a grant application narrative and budget against funder criteria. Use with Genspark via Super Agent or the named Genspark tool.
---

# Grant application writer — Genspark

[Genspark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

Draft a grant application narrative and budget against funder criteria.

## Inputs

- funder guidelines
- budget figures

## Steps

1. Write the skill as a contract: inputs, steps, grant draft pack, gate, and evidence.
2. Bound the sources it may use and what it must cite or flag as unknown.
3. Test it on an awkward case (missing data, conflicting sources) before trusting it.
4. Keep it narrow; a skill that does everything routes badly and reviews worse.
5. Review after ten uses or one bad failure, whichever comes first.

## Approval gate

A named human approves the exact message, call script, or text and its recipient list before Super Agent sends or dials. Phone calls and texts need membership, phone setup, and credits; confirm all three first.

## Evidence of completion

- The grant draft pack exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the grant draft pack were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final grant draft pack are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

One concrete run, with invented data, of the job above — draft a grant application narrative and budget against funder criteria:

- **Input:** funder guidelines and budget figures — concretely, a question from Amara Haddad with a decision due Friday 12 June, four sources already trusted, and one widely repeated claim nobody has checked.
- **Run:** the run follows the steps above, beginning: write the skill as a contract: inputs, steps, grant draft pack, gate, and evidence; the step that decides quality here is: test it on an awkward case (missing data, conflicting sources) before trusting it.
- **Output:** grant draft pack, dealing with the input material item by item and naming the single item that could not be verified explicitly at the end.
- **Human gate:** Amara Haddad reads the output against the original input before anything is sent, shared, booked, or filed as final.

## Failure modes and recovery

- **Plausible claim, invented source.** Symptom: a load-bearing statement carries a citation that does not open, or opens to a page that does not say it. Recovery: open every load-bearing citation yourself; rewrite unsupported claims as opinion or delete them, never leave the citation as decoration.
- **Findings and recommendations blurred.** Symptom: the output mixes what sources say with what the agent thinks you should do, so neither can be challenged cleanly. Recovery: separate evidence from recommendation in distinct sections and label judgement calls as judgement calls.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "test it on an awkward case (missing data, conflicting sources) before trusting it" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: funder guidelines.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Credit burn on a long run.** Symptom: a Super Agent job keeps regenerating volume instead of the agreed artefact and consumes the credit ceiling quietly. Recovery: require a checkpoint outline before the full run, state the credit ceiling in the brief, and stop a run that is producing volume rather than the artefact.

## Verification checklist

- [ ] The grant draft pack exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the grant draft pack were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final grant draft pack are filed together so the run can be reproduced or audited.
- [ ] The three claims the decision depends on each open to a dated source that actually supports them.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Material you supplied stays separate from material retrieved from the web, and confidential inputs are never pasted into external tools or shared links.
- Genspark boundary ([Safety and privacy](../../safety-and-privacy.md), "Rules that prevent most harm"): approval gates for spending, sending in your name, booking, and account changes, plus least-privilege connections and no secrets in chat.
- Least access for this job: the following are in scope — funder guidelines and budget figures — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: A named human approves the exact message, call script, or text and its recipient list before Super Agent sends or dials.

## Capability basis

This skill rests on documented Genspark capability, not on assumed features: [Capabilities](../../capabilities.md) ("Documented capabilities") documents Super Agent multi-step jobs of up to two hours that continue after the tab closes, with a per-project cloud computer in New mode. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Rules that prevent most harm"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: team pricing and credit allowances conflicted across official pages and are NOT VERIFIED here — in-product pricing wins over this page.

## Limits and NOT VERIFIED

- Call and text availability, caller identification, and per-call credit cost by country are NOT VERIFIED here.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
