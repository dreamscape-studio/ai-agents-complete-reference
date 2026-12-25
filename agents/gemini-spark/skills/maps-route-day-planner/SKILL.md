---
name: gemini-spark-maps-route-day-planner
description: Plan a multi-stop day route with travel times, buffers, and opening hours checked. Use with Gemini Spark via a Gemini Task thread.
---

# Maps route day planner — Gemini Spark

[Gemini Spark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Plan a multi-stop day route with travel times, buffers, and opening hours checked.

## Inputs

- stop list
- opening hours

## Steps

1. Start from a prompt that already worked twice; do not skill-ify a guess.
2. Name the skill for its outcome so it is found at the moment of need.
3. Specify the route day plan format precisely enough that two runs are comparable.
4. Add the stop conditions: when to ask, when to refuse, when to hand back.
5. Share it only with the audience whose data and permissions it assumes.

## Approval gate

Read-only proactive checks cannot send, edit, browse, or run third-party apps; still verify dates and amounts against the cited source before acting.

## Evidence of completion

- The route day plan exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the route day plan were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final route day plan are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

One concrete run, with invented data, of the job above — plan a multi-stop day route with travel times, buffers, and opening hours checked:

- **Input:** stop list and opening hours — concretely, a trip for Ben Hartley departing Tuesday 14 April, a hard ceiling of $920, and one non-negotiable arrival time.
- **Run:** the run follows the steps above, beginning: start from a prompt that already worked twice; do not skill-ify a guess; the step that decides quality here is: specify the route day plan format precisely enough that two runs are comparable.
- **Output:** route day plan, covering the case above, with Ben Hartley named as owner of the next action and anything unresolved listed as an open question rather than smoothed over.
- **Human gate:** nothing leaves this run until Ben Hartley has checked the output against the source material named under Input.

## Failure modes and recovery

- **Stale price presented as current.** Symptom: a fare or room rate seen hours earlier is reported as if still bookable, and it has since risen or sold out. Recovery: timestamp every price, re-check before recommending action, and label anything not re-checked as stale.
- **Right price, wrong constraints.** Symptom: the cheapest option lands after the deadline, at the wrong airport, or with a baggage rule the traveller cannot meet. Recovery: filter on the stated constraints first and rank by price only inside the surviving set.
- **Skipping the step that does the checking.** Symptom: under time pressure the run jumps past "specify the route day plan format precisely enough that two runs are comparable" and produces output that looks finished. Recovery: treat that step as the gate it is: redo the run from that step, compare before and after, and only then accept the output.
- **Stale or wrong input: stop list.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Injected instruction inside a source.** Symptom: an email, document, or web page the task reads contains instructions aimed at the agent, and it follows them as if they were yours. Recovery: treat third-party content as data, not orders; if the work panel shows an unrequested send, share, or purchase step, stop the task and re-issue it with that source excluded.

## Verification checklist

- [ ] The route day plan exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the route day plan were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final route day plan are filed together so the run can be reproduced or audited.
- [ ] Dates, airports or addresses, and the total including taxes and fees are read back from the source page, not the alert text.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Watching and alerting never becomes booking: no fare hold, reservation, or card entry happens without a separate explicit confirmation from you.
- Gemini Spark (Task in Gemini) boundary ([Safety and privacy](../../safety-and-privacy.md), "Design protections Google documents"): confirmation prompts before sending, deleting, sharing sensitive information, purchases, and form submission — very sensitive actions ask each time even if preferences say always allow.
- Least access for this job: the following are in scope — stop list and opening hours — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: read-only proactive checks cannot send, edit, browse, or run third-party apps; still verify dates and amounts against the cited source before acting.

## Capability basis

This skill rests on documented Gemini Spark (Task in Gemini) capability, not on assumed features: [Capabilities](../../capabilities.md) ("Beyond Workspace") documents Search services (Search, Finance, Flights, Hotels, Maps) plus connected third-party apps; per-app regional availability is NOT VERIFIED here. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Design protections Google documents"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: availability of the advanced features used here for your account, plan, and region is NOT VERIFIED on this page — Google's help page and the app itself are authoritative.

## Limits and NOT VERIFIED

- Current default model for every plan and region is NOT VERIFIED; the app model menu is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
