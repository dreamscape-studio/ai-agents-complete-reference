---
name: gemini-spark-internship-deadline-pipeline
description: Track internship listings, deadlines, and application status in one sheet. Use with Gemini Spark via a Gemini Task thread.
---

# Internship deadline pipeline — Gemini Spark

[Gemini Spark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Track internship listings, deadlines, and application status in one sheet.

## Inputs

- listing sources
- deadlines

## Steps

1. State the trigger: the situation where this skill should be invoked, and where it should not.
2. Give a Gemini Task thread the inputs and the exact shape of the internship tracker sheet, with one good example if you have it.
3. Run it supervised on a real case and correct the instruction, not only the output.
4. Encode the approval gate and the never-do list inside the skill itself.
5. Version the skill: date, owner, and what changed, so regressions are traceable.

## Approval gate

Approve the exact message, recipient, and attachments at the confirmation prompt before anything is sent. Never enter sign-in, payment, or sensitive details directly in the task thread; take over the browser for those fields.

## Evidence of completion

- The internship tracker sheet exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the internship tracker sheet were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final internship tracker sheet are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

One concrete run, with invented data, of the job above — track internship listings, deadlines, and application status in one sheet:

- **Input:** listing sources and deadlines — concretely, one role at Kite & Co with eight applicants and a shortlist decision due Thursday 21 May.
- **Run:** the run follows the steps above, beginning: give a Gemini Task thread the inputs and the exact shape of the internship tracker sheet, with one good example if you have it; corrections are made to the instruction itself, not only the output, and the approval gate is encoded in the skill before it is trusted again.
- **Output:** internship tracker sheet, covering the case above, with Elena Rossi named as owner of the next action and anything unresolved listed as an open question rather than smoothed over.
- **Human gate:** Elena Rossi reads the output against the original input before anything is sent, shared, booked, or filed as final.

## Failure modes and recovery

- **Screening on proxies, not criteria.** Symptom: candidates are ranked by signals that were never agreed criteria — school, gaps, phrasing — instead of the stated requirements. Recovery: score only against the written criteria, show the evidence per criterion, and drop any signal you cannot justify to the candidate.
- **Confidential candidate data spread widely.** Symptom: CVs and notes end up in shared spaces or threads beyond the people deciding. Recovery: keep candidate material in the named hiring space with named viewers, and delete or archive it on the stated retention schedule.
- **Scheduling before a watched run.** Symptom: the wording is put on a schedule although it has never been watched end to end, so its first failure happens unattended. Recovery: run it once supervised, inspect the work panel, fix the wording, and only then schedule it with a clear trigger and stop condition.
- **Stale or wrong input: listing sources.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Injected instruction inside a source.** Symptom: an email, document, or web page the task reads contains instructions aimed at the agent, and it follows them as if they were yours. Recovery: treat third-party content as data, not orders; if the work panel shows an unrequested send, share, or purchase step, stop the task and re-issue it with that source excluded.

## Verification checklist

- [ ] The internship tracker sheet exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the internship tracker sheet were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final internship tracker sheet are filed together so the run can be reproduced or audited.
- [ ] Each shortlisted or rejected candidate has criterion-by-criterion evidence a second reviewer can re-check.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- No rejection, offer, or interview commitment is sent from this skill; a named human decides and communicates every outcome.
- Gemini Spark (Task in Gemini) boundary ([Safety and privacy](../../safety-and-privacy.md), "Design protections Google documents"): confirmation prompts before sending, deleting, sharing sensitive information, purchases, and form submission — very sensitive actions ask each time even if preferences say always allow.
- Least access for this job: the following are in scope — listing sources and deadlines — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: approve the exact message, recipient, and attachments at the confirmation prompt before anything is sent.

## Capability basis

This skill rests on documented Gemini Spark (Task in Gemini) capability, not on assumed features: [Capabilities](../../capabilities.md) ("Workspace actions (help page)") documents documented Gmail, Calendar, Drive, Docs, Sheets, Slides, Keep, and Google Tasks actions, with confirmation before sensitive steps. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Design protections Google documents"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: availability of the advanced features used here for your account, plan, and region is NOT VERIFIED on this page — Google's help page and the app itself are authoritative.

## Limits and NOT VERIFIED

- The feature is experimental; Google warns mistakes and unintended actions are possible, and prompt injection from email, sites, or documents is a documented risk.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
