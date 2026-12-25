---
name: gemini-spark-medical-bill-dispute-organiser
description: Organise medical bills, insurer letters, and payment deadlines into one tracker. Use with Gemini Spark via a Gemini Task thread.
---

# Medical bill dispute organiser — Gemini Spark

[Gemini Spark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Organise medical bills, insurer letters, and payment deadlines into one tracker.

## Inputs

- bill letters
- policy details

## Steps

1. State the trigger: the situation where this skill should be invoked, and where it should not.
2. Give a Gemini Task thread the inputs and the exact shape of the medical bill tracker, with one good example if you have it.
3. Run it supervised on a real case and correct the instruction, not only the output.
4. Encode the approval gate and the never-do list inside the skill itself.
5. Version the skill: date, owner, and what changed, so regressions are traceable.

## Approval gate

Approve exactly which files, photos, or account data leave Google services. Safety checks pause before sharing health, financial, or government-ID information; treat that pause as a stop, not a formality.

## Evidence of completion

- The medical bill tracker exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the medical bill tracker were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final medical bill tracker are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

Invented example, using this skill exactly as written — organise medical bills, insurer letters, and payment deadlines into one tracker:

- **Input:** bill letters and policy details — concretely, three bills from Bluepeak Studio and one insurer letter, the oldest dated Thursday 21 May, with one duplicate charge of $645.
- **Run:** the run follows the steps above, beginning: give a Gemini Task thread the inputs and the exact shape of the medical bill tracker, with one good example if you have it; corrections are made to the instruction itself, not only the output, and the approval gate is encoded in the skill before it is trusted again.
- **Output:** medical bill tracker for the case above, dated, with a source or source reference beside every figure and date, and the one ambiguous item flagged for Amara Haddad instead of guessed.
- **Human gate:** Amara Haddad approves the exact output — not a summary of it — before it is used.

## Failure modes and recovery

- **Duplicate treated as a second debt.** Symptom: the same provider charge appears twice under slightly different dates and both rows are carried as amounts owed. Recovery: match on provider, date of service, and amount before totalling; move suspected duplicates to an open-questions list instead of the payable total.
- **Explanation of benefits missing.** Symptom: a bill is listed as due while the insurer statement that would reduce it was never found. Recovery: mark the row 'awaiting EOB', exclude it from any payment suggestion, and name the missing document explicitly.
- **Scheduling before a watched run.** Symptom: the wording is put on a schedule although it has never been watched end to end, so its first failure happens unattended. Recovery: run it once supervised, inspect the work panel, fix the wording, and only then schedule it with a clear trigger and stop condition.
- **Stale or wrong input: bill letters.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Injected instruction inside a source.** Symptom: an email, document, or web page the task reads contains instructions aimed at the agent, and it follows them as if they were yours. Recovery: treat third-party content as data, not orders; if the work panel shows an unrequested send, share, or purchase step, stop the task and re-issue it with that source excluded.

## Verification checklist

- [ ] The medical bill tracker exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the medical bill tracker were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final medical bill tracker are filed together so the run can be reproduced or audited.
- [ ] Every amount owed traces to a bill or insurer statement you can open, and duplicates are flagged rather than summed.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Health details stay minimal: provider, date, and amount only — no diagnosis or treatment detail is copied into summaries, chats, or shared files.
- Gemini Spark (Task in Gemini) boundary ([Safety and privacy](../../safety-and-privacy.md), "Design protections Google documents"): built-in safety checks pause before sharing health, financial, or government-ID information with a website or connected app, and confirmation prompts precede purchases and financial transactions.
- Least access for this job: the following are in scope — bill letters and policy details — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: approve exactly which files, photos, or account data leave Google services.

## Capability basis

This skill rests on documented Gemini Spark (Task in Gemini) capability, not on assumed features: [Capabilities](../../capabilities.md) ("Workspace actions (help page)") documents documented Gmail, Calendar, Drive, Docs, Sheets, Slides, Keep, and Google Tasks actions, with confirmation before sensitive steps. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Design protections Google documents"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: availability of the advanced features used here for your account, plan, and region is NOT VERIFIED on this page — Google's help page and the app itself are authoritative.

## Limits and NOT VERIFIED

- Personal Google Account only for tasks; work and school accounts are not supported for now, and EEA, Nigeria, Switzerland, and the UK are excluded per the help page.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
