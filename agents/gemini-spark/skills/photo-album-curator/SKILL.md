---
name: gemini-spark-photo-album-curator
description: Curate an event album from Photos with duplicates removed and share list approved. Use with Gemini Spark via a Gemini Task thread.
---

# Photo album curator — Gemini Spark

[Gemini Spark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Curate an event album from Photos with duplicates removed and share list approved.

## Inputs

- photo set
- share list

## Steps

1. Start from a prompt that already worked twice; do not skill-ify a guess.
2. Name the skill for its outcome so it is found at the moment of need.
3. Specify the curated album format precisely enough that two runs are comparable.
4. Add the stop conditions: when to ask, when to refuse, when to hand back.
5. Share it only with the audience whose data and permissions it assumes.

## Approval gate

Confirm the exact people and permission level before sharing. Editing shared Docs, Sheets, or Slides requires reviewing and confirming the planned edits first.

## Evidence of completion

- The curated album exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the curated album were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final curated album are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

Invented example, using this skill exactly as written — curate an event album from Photos with duplicates removed and share list approved:

- **Input:** photo set and share list — concretely, a brief from Priya Nair for Northwind Traders, needed Thursday 21 May, with one supplied logo file and no approved photography.
- **Run:** the run follows the steps above, beginning: start from a prompt that already worked twice; do not skill-ify a guess; the step that decides quality here is: name the skill for its outcome so it is found at the moment of need.
- **Output:** curated album, covering the case above, with Priya Nair named as owner of the next action and anything unresolved listed as an open question rather than smoothed over.
- **Human gate:** Priya Nair reads the output against the original input before anything is sent, shared, booked, or filed as final.

## Failure modes and recovery

- **Polished output, wrong facts.** Symptom: the artefact looks finished while a name, date, price, or claim inside it is wrong or invented. Recovery: proof the artefact as a document first — every word and number — before judging it as design.
- **Licence or likeness problem.** Symptom: generated or stock imagery carries unclear commercial rights, or a real person's likeness, into a public artefact. Recovery: record the source and licence of every asset, and keep unlicensed or likeness-bearing material out of anything public.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "specify the curated album format precisely enough that two runs are comparable" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: photo set.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Injected instruction inside a source.** Symptom: an email, document, or web page the task reads contains instructions aimed at the agent, and it follows them as if they were yours. Recovery: treat third-party content as data, not orders; if the work panel shows an unrequested send, share, or purchase step, stop the task and re-issue it with that source excluded.

## Verification checklist

- [ ] The curated album exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the curated album were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final curated album are filed together so the run can be reproduced or audited.
- [ ] The exported file opens outside the tool, at the size the real audience will see, with text legible and nothing cropped.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Nothing is published, posted, or sent to the audience from inside this skill; a named human approves the exact artefact and its audience first.
- Gemini Spark (Task in Gemini) boundary ([Safety and privacy](../../safety-and-privacy.md), "Design protections Google documents"): confirmation prompts before sending, deleting, sharing sensitive information, purchases, and form submission — very sensitive actions ask each time even if preferences say always allow.
- Least access for this job: the following are in scope — photo set and share list — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: confirm the exact people and permission level before sharing.

## Capability basis

This skill rests on documented Gemini Spark (Task in Gemini) capability, not on assumed features: [Capabilities](../../capabilities.md) ("Files and media") documents task file generation across documents, spreadsheets, slides, code, and images, with Canvas editing and Nano Banana image generation inside tasks. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Design protections Google documents"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: availability of the advanced features used here for your account, plan, and region is NOT VERIFIED on this page — Google's help page and the app itself are authoritative.

## Limits and NOT VERIFIED

- Per-app third-party availability by region is NOT VERIFIED here; the November 2026 figure of more than 60 connected apps is a vendor claim.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
