---
name: gemini-spark-restaurant-reservation-planner
description: Compare restaurants and prepare a reservation request with date, party size, and dietary needs. Use with Gemini Spark via a Gemini Task thread.
---

# Restaurant reservation planner — Gemini Spark

[Gemini Spark reference](../../README.md) | [skills index](../README.md) | [Capabilities](../../capabilities.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Gemini Spark was renamed Task / Tasks in Gemini. Confirm feature, region, account type, and plan availability in the app before relying on any step; advanced calls, texting, and payments started in the US.

## When to use

Compare restaurants and prepare a reservation request with date, party size, and dietary needs.

## Inputs

- date and party
- preferences

## Steps

1. State the trigger: the situation where this skill should be invoked, and where it should not.
2. Give a Gemini Task thread the inputs and the exact shape of the reservation request pack, with one good example if you have it.
3. Run it supervised on a real case and correct the instruction, not only the output.
4. Encode the approval gate and the never-do list inside the skill itself.
5. Version the skill: date, owner, and what changed, so regressions are traceable.

## Approval gate

Set the Google Pay spending cap before checkout and approve the final total, merchant, and delivery details at the confirmation prompt. Keep the Wallet receipt outside the task thread.

## Evidence of completion

- The reservation request pack exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the reservation request pack were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final reservation request pack are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Worked example

Worked example (invented data, real shape of the job): compare restaurants and prepare a reservation request with date, party size, and dietary needs.

- **Input:** date and party and preferences — concretely, a trip for Sara Lindqvist departing Monday 7 September, a hard ceiling of $496, and one non-negotiable arrival time.
- **Run:** the run follows the steps above, beginning: give a Gemini Task thread the inputs and the exact shape of the reservation request pack, with one good example if you have it; corrections are made to the instruction itself, not only the output, and the approval gate is encoded in the skill before it is trusted again.
- **Output:** reservation request pack, covering the case above, with Sara Lindqvist named as owner of the next action and anything unresolved listed as an open question rather than smoothed over.
- **Human gate:** nothing leaves this run until Sara Lindqvist has checked the output against the source material named under Input.

## Failure modes and recovery

- **Stale price presented as current.** Symptom: a fare or room rate seen hours earlier is reported as if still bookable, and it has since risen or sold out. Recovery: timestamp every price, re-check before recommending action, and label anything not re-checked as stale.
- **Right price, wrong constraints.** Symptom: the cheapest option lands after the deadline, at the wrong airport, or with a baggage rule the traveller cannot meet. Recovery: filter on the stated constraints first and rank by price only inside the surviving set.
- **Scheduling before a watched run.** Symptom: the wording is put on a schedule although it has never been watched end to end, so its first failure happens unattended. Recovery: run it once supervised, inspect the work panel, fix the wording, and only then schedule it with a clear trigger and stop condition.
- **Stale or wrong input: date and party.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Injected instruction inside a source.** Symptom: an email, document, or web page the task reads contains instructions aimed at the agent, and it follows them as if they were yours. Recovery: treat third-party content as data, not orders; if the work panel shows an unrequested send, share, or purchase step, stop the task and re-issue it with that source excluded.

## Verification checklist

- [ ] The reservation request pack exists, is dated, and names its owner and reviewer.
- [ ] Sources for every date, amount, and name in the reservation request pack were opened and checked, not trusted from a summary.
- [ ] The instruction used, its inputs, and the final reservation request pack are filed together so the run can be reproduced or audited.
- [ ] Dates, airports or addresses, and the total including taxes and fees are read back from the source page, not the alert text.
- [ ] The output names what it could not find or verify in the inputs instead of filling the gap with a plausible guess.
- [ ] The approval boundary set before the run was honoured: nothing was sent, spent, booked, deleted, shared, or submitted beyond it.

## Safety boundaries

- Watching and alerting never becomes booking: no fare hold, reservation, or card entry happens without a separate explicit confirmation from you.
- Gemini Spark (Task in Gemini) boundary ([Safety and privacy](../../safety-and-privacy.md), "Design protections Google documents"): confirmation prompts before sending, deleting, sharing sensitive information, purchases, and form submission — very sensitive actions ask each time even if preferences say always allow.
- Least access for this job: the following are in scope — date and party and preferences — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: set the Google Pay spending cap before checkout and approve the final total, merchant, and delivery details at the confirmation prompt.

## Capability basis

This skill rests on documented Gemini Spark (Task in Gemini) capability, not on assumed features: [Capabilities](../../capabilities.md) ("Beyond Workspace") documents Search services (Search, Finance, Flights, Hotels, Maps) plus connected third-party apps; per-app regional availability is NOT VERIFIED here. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Design protections Google documents"). Where this page goes beyond those documented surfaces, treat the extra step as your own process design, not a product promise. NOT VERIFIED: availability of the advanced features used here for your account, plan, and region is NOT VERIFIED on this page — Google's help page and the app itself are authoritative.

## Limits and NOT VERIFIED

- Exact compute allowances per plan and current prices in any specific country after May 2026 are NOT VERIFIED here; the app is authoritative.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
