---
name: gemini-spark-notebook-synthesis-writer
description: Synthesise Notebook sources into a structured brief with citations per claim. Use with Gemini Spark via a Gemini Task thread.
---

# Notebook synthesis writer — Gemini Spark

[Gemini Spark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Synthesise Notebook sources into a structured brief with citations per claim.

## Inputs

- notebook sources
- question

## Steps

1. Write the skill as a contract: inputs, steps, synthesis brief, gate, and evidence.
2. Bound the sources it may use and what it must cite or flag as unknown.
3. Test it on an awkward case (missing data, conflicting sources) before trusting it.
4. Keep it narrow; a skill that does everything routes badly and reviews worse.
5. Review after ten uses or one bad failure, whichever comes first.

## Approval gate

Read-only proactive checks cannot send, edit, browse, or run third-party apps; still verify dates and amounts against the cited source before acting.

## Evidence of completion

- The synthesis brief exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the synthesis brief were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final synthesis brief are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

Invented example, using this skill exactly as written — synthesise Notebook sources into a structured brief with citations per claim:

- **Input:** notebook sources and question — concretely, a question from Ben Hartley with a decision due Tuesday 14 April, four sources already trusted, and one widely repeated claim nobody has checked.
- **Run:** the run follows the steps above, beginning: write the skill as a contract: inputs, steps, synthesis brief, gate, and evidence; the step that decides quality here is: bound the sources it may use and what it must cite or flag as unknown.
- **Output:** synthesis brief for the case above, dated, with a source or source reference beside every figure and date, and the one ambiguous item flagged for Ben Hartley instead of guessed.
- **Human gate:** nothing leaves this run until Ben Hartley has checked the output against the source material named under Input.

## Failure modes and recovery

- **Plausible claim, invented source.** Symptom: a load-bearing statement carries a citation that does not open, or opens to a page that does not say it. Recovery: open every load-bearing citation yourself; rewrite unsupported claims as opinion or delete them, never leave the citation as decoration.
- **Findings and recommendations blurred.** Symptom: the output mixes what sources say with what the agent thinks you should do, so neither can be challenged cleanly. Recovery: separate evidence from recommendation in distinct sections and label judgement calls as judgement calls.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "test it on an awkward case (missing data, conflicting sources) before trusting it" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: notebook sources.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Injected instruction inside a source.** Symptom: an email, document, or web page the task reads contains instructions aimed at the agent, and it follows them as if they were yours. Recovery: treat third-party content as data, not orders; if the work panel shows an unrequested send, share, or purchase step, stop the task and re-issue it with that source excluded.

## Verification checklist

- [ ] The synthesis brief exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the synthesis brief were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final synthesis brief are filed together so the run can be reproduced or audited.
- [ ] The three claims the decision depends on each open to a dated source that actually supports them.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Material you supplied stays separate from material retrieved from the web, and confidential inputs are never pasted into external tools or shared links.
- Gemini Spark (Task in Gemini) boundary ([Safety and privacy](../../safety-and-privacy.md), "Design protections Google documents"): confirmation prompts before sending, deleting, sharing sensitive information, purchases, and form submission — very sensitive actions ask each time even if preferences say always allow.
- Least access for this job: the following are in scope — notebook sources and question — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: read-only proactive checks cannot send, edit, browse, or run third-party apps; still verify dates and amounts against the cited source before acting.

## Capability basis

This skill rests on documented Gemini Spark (Task in Gemini) capability, not on assumed features: [Capabilities](../../capabilities.md) ("Workspace actions (help page)") documents documented Gmail, Calendar, Drive, Docs, Sheets, Slides, Keep, and Google Tasks actions, with confirmation before sensitive steps. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Design protections Google documents"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: availability of the advanced features used here for your account, plan, and region is NOT VERIFIED on this page — Google's help page and the app itself are authoritative.

## Limits and NOT VERIFIED

- Current default model for every plan and region is NOT VERIFIED; the app model menu is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
