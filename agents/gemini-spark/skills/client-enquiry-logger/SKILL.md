---
name: gemini-spark-client-enquiry-logger
description: Log client enquiries from Gmail into a lead sheet with source, need, and next action. Use with Gemini Spark via a Gemini Task thread.
---

# Client enquiry logger — Gemini Spark

[Gemini Spark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Log client enquiries from Gmail into a lead sheet with source, need, and next action.

## Inputs

- enquiry mail
- lead sheet

## Steps

1. Start from a prompt that already worked twice; do not skill-ify a guess.
2. Name the skill for its outcome so it is found at the moment of need.
3. Specify the lead log entries format precisely enough that two runs are comparable.
4. Add the stop conditions: when to ask, when to refuse, when to hand back.
5. Share it only with the audience whose data and permissions it assumes.

## Approval gate

Approve exactly which files, photos, or account data leave Google services. Safety checks pause before sharing health, financial, or government-ID information; treat that pause as a stop, not a formality.

## Evidence of completion

- The lead log entries exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the lead log entries were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final lead log entries are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

Worked example (invented data, real shape of the job): log client enquiries from Gmail into a lead sheet with source, need, and next action.

- **Input:** enquiry mail and lead sheet — concretely, one active matter for Bluepeak Studio owned by David Chen, last touched Monday 9 March, with one promise outstanding.
- **Run:** the run follows the steps above, beginning: start from a prompt that already worked twice; do not skill-ify a guess; the step that decides quality here is: specify the lead log entries format precisely enough that two runs are comparable.
- **Output:** lead log entries, dealing with the input material item by item and naming the single item that could not be verified explicitly at the end.
- **Human gate:** David Chen approves the exact output — not a summary of it — before it is used.

## Failure modes and recovery

- **Client contexts bleeding together.** Symptom: detail from one client's matter surfaces in another client's summary, draft, or shared space. Recovery: keep one client per space, channel, and thread; check names and attachments against the intended client before anything is shared.
- **Stale status reported as current.** Symptom: the digest repeats last week's position because the newest thread or call was never pulled in. Recovery: date every status claim and pull the most recent source before reporting; flag anything older than the reporting window.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "specify the lead log entries format precisely enough that two runs are comparable" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: enquiry mail.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Injected instruction inside a source.** Symptom: an email, document, or web page the task reads contains instructions aimed at the agent, and it follows them as if they were yours. Recovery: treat third-party content as data, not orders; if the work panel shows an unrequested send, share, or purchase step, stop the task and re-issue it with that source excluded.

## Verification checklist

- [ ] The lead log entries exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the lead log entries were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final lead log entries are filed together so the run can be reproduced or audited.
- [ ] Every client named in the output is the intended client, and each status line carries a date and a source.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Client material is visible only to the people named for that client; sharing wider is a separate decision, never a side effect.
- Gemini Spark (Task in Gemini) boundary ([Safety and privacy](../../safety-and-privacy.md), "Design protections Google documents"): confirmation prompts before sending, deleting, sharing sensitive information, purchases, and form submission — very sensitive actions ask each time even if preferences say always allow.
- Least access for this job: the following are in scope — enquiry mail and lead sheet — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: approve exactly which files, photos, or account data leave Google services.

## Capability basis

This skill rests on documented Gemini Spark (Task in Gemini) capability, not on assumed features: [Capabilities](../../capabilities.md) ("Workspace actions (help page)") documents documented Gmail, Calendar, Drive, Docs, Sheets, Slides, Keep, and Google Tasks actions, with confirmation before sensitive steps. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Design protections Google documents"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: availability of the advanced features used here for your account, plan, and region is NOT VERIFIED on this page — Google's help page and the app itself are authoritative.

## Limits and NOT VERIFIED

- Personal Google Account only for tasks; work and school accounts are not supported for now, and EEA, Nigeria, Switzerland, and the UK are excluded per the help page.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
