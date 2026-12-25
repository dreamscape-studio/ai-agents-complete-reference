---
name: gemini-spark-canvas-document-editor
description: Edit long Markdown in Canvas with structure, links, and export format decided up front. Use with Gemini Spark via a Gemini Task thread.
---

# Canvas document editor — Gemini Spark

[Gemini Spark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Edit long Markdown in Canvas with structure, links, and export format decided up front.

## Inputs

- draft text
- export format

## Steps

1. State the trigger: the situation where this skill should be invoked, and where it should not.
2. Give a Gemini Task thread the inputs and the exact shape of the edited Canvas document, with one good example if you have it.
3. Run it supervised on a real case and correct the instruction, not only the output.
4. Encode the approval gate and the never-do list inside the skill itself.
5. Version the skill: date, owner, and what changed, so regressions are traceable.

## Approval gate

A human approves the exact final text, file, or listing and its audience before posting, submitting, or sharing publicly.

## Evidence of completion

- The edited Canvas document exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the edited Canvas document were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final edited Canvas document are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

One concrete run, with invented data, of the job above — edit long Markdown in Canvas with structure, links, and export format decided up front:

- **Input:** draft text and export format — concretely, a brief from Sara Lindqvist for Kite & Co, needed Friday 12 June, with one supplied logo file and no approved photography.
- **Run:** the run follows the steps above, beginning: give a Gemini Task thread the inputs and the exact shape of the edited Canvas document, with one good example if you have it; corrections are made to the instruction itself, not only the output, and the approval gate is encoded in the skill before it is trusted again.
- **Output:** edited Canvas document for the case above, dated, with a source or source reference beside every figure and date, and the one ambiguous item flagged for Sara Lindqvist instead of guessed.
- **Human gate:** Sara Lindqvist reads the output against the original input before anything is sent, shared, booked, or filed as final.

## Failure modes and recovery

- **Polished output, wrong facts.** Symptom: the artefact looks finished while a name, date, price, or claim inside it is wrong or invented. Recovery: proof the artefact as a document first — every word and number — before judging it as design.
- **Licence or likeness problem.** Symptom: generated or stock imagery carries unclear commercial rights, or a real person's likeness, into a public artefact. Recovery: record the source and licence of every asset, and keep unlicensed or likeness-bearing material out of anything public.
- **Scheduling before a watched run.** Symptom: the wording is put on a schedule although it has never been watched end to end, so its first failure happens unattended. Recovery: run it once supervised, inspect the work panel, fix the wording, and only then schedule it with a clear trigger and stop condition.
- **Stale or wrong input: draft text.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Injected instruction inside a source.** Symptom: an email, document, or web page the task reads contains instructions aimed at the agent, and it follows them as if they were yours. Recovery: treat third-party content as data, not orders; if the work panel shows an unrequested send, share, or purchase step, stop the task and re-issue it with that source excluded.

## Verification checklist

- [ ] The edited Canvas document exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the edited Canvas document were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final edited Canvas document are filed together so the run can be reproduced or audited.
- [ ] The exported file opens outside the tool, at the size the real audience will see, with text legible and nothing cropped.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Nothing is published, posted, or sent to the audience from inside this skill; a named human approves the exact artefact and its audience first.
- Gemini Spark (Task in Gemini) boundary ([Safety and privacy](../../safety-and-privacy.md), "Design protections Google documents"): confirmation prompts before sending, deleting, sharing sensitive information, purchases, and form submission — very sensitive actions ask each time even if preferences say always allow.
- Least access for this job: the following are in scope — draft text and export format — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: A human approves the exact final text, file, or listing and its audience before posting, submitting, or sharing publicly.

## Capability basis

This skill rests on documented Gemini Spark (Task in Gemini) capability, not on assumed features: [Capabilities](../../capabilities.md) ("Files and media") documents task file generation across documents, spreadsheets, slides, code, and images, with Canvas editing and Nano Banana image generation inside tasks. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Design protections Google documents"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: availability of the advanced features used here for your account, plan, and region is NOT VERIFIED on this page — Google's help page and the app itself are authoritative.

## Limits and NOT VERIFIED

- Generated files and images can contain factual or visual errors; unsourced output is a draft until checked.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
