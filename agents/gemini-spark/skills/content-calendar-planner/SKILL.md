---
name: gemini-spark-content-calendar-planner
description: Plan a month of content from themes, assets, and publishing dates in Sheets. Use with Gemini Spark via a Gemini Task thread.
---

# Content calendar planner — Gemini Spark

[Gemini Spark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Plan a month of content from themes, assets, and publishing dates in Sheets.

## Inputs

- theme list
- asset folder

## Steps

1. Write the skill as a contract: inputs, steps, content calendar sheet, gate, and evidence.
2. Bound the sources it may use and what it must cite or flag as unknown.
3. Test it on an awkward case (missing data, conflicting sources) before trusting it.
4. Keep it narrow; a skill that does everything routes badly and reviews worse.
5. Review after ten uses or one bad failure, whichever comes first.

## Approval gate

A human approves the exact final text, file, or listing and its audience before posting, submitting, or sharing publicly.

## Evidence of completion

- The content calendar sheet exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the content calendar sheet were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final content calendar sheet are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

Invented example, using this skill exactly as written — plan a month of content from themes, assets, and publishing dates in Sheets:

- **Input:** theme list and asset folder — concretely, a brief from Ben Hartley for Copperline Media, needed Thursday 21 May, with one supplied logo file and no approved photography.
- **Run:** the run follows the steps above, beginning: write the skill as a contract: inputs, steps, content calendar sheet, gate, and evidence; the step that decides quality here is: keep it narrow; a skill that does everything routes badly and reviews worse.
- **Output:** content calendar sheet, covering the case above, with Ben Hartley named as owner of the next action and anything unresolved listed as an open question rather than smoothed over.
- **Human gate:** Ben Hartley approves the exact output — not a summary of it — before it is used.

## Failure modes and recovery

- **Polished output, wrong facts.** Symptom: the artefact looks finished while a name, date, price, or claim inside it is wrong or invented. Recovery: proof the artefact as a document first — every word and number — before judging it as design.
- **Licence or likeness problem.** Symptom: generated or stock imagery carries unclear commercial rights, or a real person's likeness, into a public artefact. Recovery: record the source and licence of every asset, and keep unlicensed or likeness-bearing material out of anything public.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "test it on an awkward case (missing data, conflicting sources) before trusting it" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: theme list.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Injected instruction inside a source.** Symptom: an email, document, or web page the task reads contains instructions aimed at the agent, and it follows them as if they were yours. Recovery: treat third-party content as data, not orders; if the work panel shows an unrequested send, share, or purchase step, stop the task and re-issue it with that source excluded.

## Verification checklist

- [ ] The content calendar sheet exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the content calendar sheet were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final content calendar sheet are filed together so the run can be reproduced or audited.
- [ ] The exported file opens outside the tool, at the size the real audience will see, with text legible and nothing cropped.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Nothing is published, posted, or sent to the audience from inside this skill; a named human approves the exact artefact and its audience first.
- Gemini Spark (Task in Gemini) boundary ([Safety and privacy](../../safety-and-privacy.md), "Design protections Google documents"): confirmation prompts before sending, deleting, sharing sensitive information, purchases, and form submission — very sensitive actions ask each time even if preferences say always allow.
- Least access for this job: the following are in scope — theme list and asset folder — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: A human approves the exact final text, file, or listing and its audience before posting, submitting, or sharing publicly.

## Capability basis

This skill rests on documented Gemini Spark (Task in Gemini) capability, not on assumed features: [Capabilities](../../capabilities.md) ("Workspace actions (help page)") documents documented Gmail, Calendar, Drive, Docs, Sheets, Slides, Keep, and Google Tasks actions, with confirmation before sensitive steps. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Design protections Google documents"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: availability of the advanced features used here for your account, plan, and region is NOT VERIFIED on this page — Google's help page and the app itself are authoritative.

## Limits and NOT VERIFIED

- Generated files and images can contain factual or visual errors; unsourced output is a draft until checked.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
