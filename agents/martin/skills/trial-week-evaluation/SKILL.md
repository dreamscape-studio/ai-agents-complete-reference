---
name: martin-trial-week-evaluation
description: Trial Week Evaluation with Martin, the single-user executive-assistant style agent. Use when the documented 7-day free trial is short; waste none of it.
---

# Trial Week Evaluation (Martin)

[Martin overview](../../README.md) | [All Martin skills](../README.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence. Martin capabilities below are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Confirm current features, plan entitlements and prices in official Martin sources before relying on them.

## When to use
The documented 7-day free trial is short; waste none of it.

## Grounding
This skill uses only documented Martin surfaces: email reading, drafting and replying with Gmail labels or Outlook folders; calendar reading, creation, updating and rescheduling including recurring events and Meet links; to-dos, reminders and notes; research; texting and calling contacts after phone-number connection and iOS contact sync; image analysis and PDF/TXT/CSV parsing; and, on Pro, wake-up briefing calls, daily email digest, Cc-to-schedule and proactive drafts or triage. Anything beyond that is marked NOT VERIFIED in this reference and must be confirmed in official sources.

## Steps
1. Day one: connect one calendar and one inbox, run harmless tasks
2. Midweek: test one outward action with approval, for example a draft-then-send
3. Test the channel you will actually use daily
4. Write the verdict before the trial converts

## Guardrail
Cancel-anytime still requires you to cancel; set your own reminder.

## Evidence of done
Trial scorecard with pass or fail per tested capability.

## Worked example

Scenario: choosing between three options before Thursday, where the cheapest looks best until its limits are read closely. The job is trial week evaluation. Hand Martin the inputs in one message, with the approval gate stated before any action.

Inputs handed over:
- The material behind "trial week evaluation", gathered before the request is sent
- Plus, stated up front: the decision criteria in priority order, the budget ceiling, and what would disqualify an option outright.

Request: "Trial week evaluation. Constraints: the decision criteria in priority order, the budget ceiling, and what would disqualify an option outright. Show me the exact proposal first and wait for my yes before sending, spending, booking or changing anything shared."

Output that counts: Trial scorecard with pass or fail per tested capability, produced for the Thursday case above rather than as a generic summary — every name, date and figure in it traceable to the inputs listed.

## Failure modes and recovery

- **The named pitfall — cancel-anytime still requires you to cancel; set your own reminder.** Recovery: stop the run at that point, undo or correct the affected item, and tighten the instruction so the next run names this case explicitly.
- **The shortlist repeats marketing claims as facts, with no source or date behind them.** Recovery: require a source and check date per claim; anything unsourced is labelled NOT VERIFIED in the brief.
- **Options are compared on different terms (one monthly, one yearly, one without fees).** Recovery: normalise every option to the same period and all-in cost before ranking.
- **The brief recommends confidently while the decisive fact (availability, eligibility, licence) was never checked.** Recovery: name the decisive fact, check it in the primary source, and only then accept a recommendation.

## Verification checklist

- [ ] The evidence this skill promises actually exists: trial scorecard with pass or fail per tested capability.
- [ ] The middle step was really done, not skipped: "test the channel you will actually use daily".
- [ ] Each load-bearing claim carries a source and date.
- [ ] All options are costed on identical terms.
- [ ] Unconfirmed points are marked NOT VERIFIED, not smoothed over.
- [ ] Anything that could not be confirmed is written down as NOT VERIFIED with an owner, not left as an assumption.

## Safety boundaries

- Research reads public sources; it does not sign up, pay, or hand over personal details to 'check' an option.
- Sponsored or affiliate material is treated as advertising, not evidence.
- A recommendation that spends money still passes your approval gate like any other spend.
- Martin-specific boundary: contact texting/calling needs phone-number connection and iOS contact sync (no Android app was found), key background features are Pro-only, and continuity is NOT VERIFIED — secondary reporting says the founders pivoted in Jan 2026 while plans remained on sale, with no official status notice found. Keep your own copies of anything this skill produces so a pivot or shutdown cannot take it with it (see [safety and privacy](../../safety-and-privacy.md)).

## Capability grounding

No capability row in [Martin capabilities](../../capabilities.md) names this exact job, so treat the agent's ability to do it end-to-end as NOT VERIFIED and confirm it in official sources before relying on it. The safety rules above follow [Martin safety and privacy](../../safety-and-privacy.md); documented capabilities are vendor or reported claims, not independently verified performance, and anything beyond them stays NOT VERIFIED until confirmed in official Martin sources.
## Failure handling
- If Martin cannot show the evidence above, treat the task as not done and ask what it actually accessed or changed.
- If a step would send, spend, book or move something beyond the approval you gave, stop and re-approve explicitly.
- Record the failure type in your weekly review so the same instruction is tightened once, not relearned weekly.
