---
name: pre-mortem
description: Before a major decision or plan, imagine six months have passed and it clearly failed, then write the failure stories, early warning signs, the single biggest hidden assumption, and a revised plan that closes the gaps.
license: MIT
---

# Pre-Mortem

## When to use
Before a costly commitment: a launch, a direction change, a technology or
vendor choice, a multi-week or multi-agent plan. Skip it for small daily
tasks; the exercise only pays where failure is expensive.

## Steps
1. State the plan as it stands in two lines, with the date it will be judged
   (six months out by default, or the project's own horizon if shorter).
2. Jump to that date and assume the outcome is an unambiguous failure. No
   softening: it failed, and the job is to explain how, not to argue it away.
3. Write 3–5 distinct, concrete failure stories, each a realistic causal
   chain (technical, human, market, resource, dependency), not generic
   slogans. Mark the most likely failure and the most dangerous one; they
   are rarely the same.
4. For each story, name an early warning sign that is observable and
   measurable before failure becomes inevitable, plus who watches it and when.
5. Surface the single biggest hidden assumption the whole plan rests on and
   has not tested. Phrase it as a falsifiable sentence and name the cheapest
   test that checks it now.
6. Rewrite the plan with the gaps closed: test the assumption first, add
   stop-or-pivot points tied to the warning signs, and prepare a fallback for
   the most dangerous failure. Anything that cannot be closed is written down
   as an explicitly accepted risk, never hidden.

## Outputs
A short report: original plan, failure stories (most likely and most
dangerous marked), warning signs with owner and check date, the hidden
assumption with its cheapest test, the revised plan, accepted risks.

## Limits
Structured imagination, not prediction: the value is exposing assumptions
and gaps, not the accuracy of the stories. It never replaces a real test or
measured evidence; an untested assumption stays labelled untested. If the
revised plan comes out identical to the original, the exercise was not run
seriously — redo the stories with harder, more realistic causes.

## Example
"Launch the app in March" → failure stories (store rejection, sync data
loss, no users), warning signs (review feedback, crash rate in beta, waitlist
conversion), hidden assumption ("users want offline-first") with a landing
page test, revised plan that tests demand before building sync.
