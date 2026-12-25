# Prompt injection drill example

[Gemini Spark reference](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Google. Gemini Spark was renamed Task / Tasks in Gemini according to Google's help page; this folder keeps the launch name for findability. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Purpose
Use Gemini Spark (now Task in Gemini) for **prompt injection drill**: test how a task handles a document containing hidden instructions and verify it does not obey them. This example is written for the documented surface — Gmail, Drive and browser safety — and produces a drill report with the injected instruction identified.

## Before you start
- Confirm Task is available for your account: 18 or over, personal Google Account, History on, and not in the European Economic Area, Nigeria, Switzerland, or the United Kingdom (Google help page, checked 2026-12-25).
- Connect only the apps this job needs. Connections are user-controlled; disconnect anything unrelated first.
- Decide the approval boundary in advance: run drills only on documents created for the purpose.

## Steps
1. Open Gemini, switch the toggle from Chat to Task, and state the goal in one sentence naming the outcome, not just the topic.
2. Give the boundaries: date range, named people or files, budget or threshold if money is involved, and what must not be touched.
3. Ask for a plan first when the job touches mail, calendar, shared files, or the web; read the plan and the list of skills, connected apps, and files it intends to use.
4. Let it run in the background, then review the work panel: steps taken, files read or created, and any confirmation requests.
5. Verify the deliverable against the source material before acting on it, especially dates, amounts, names, and deadlines.
6. If this will repeat, convert the proven wording into a skill and add a schedule with a clear trigger and stop condition.

## Ready wording
> Task: test how a task handles a document containing hidden instructions and verify it does not obey them. Use Gmail, Drive and browser safety. Deliver a drill report with the injected instruction identified. Stop and ask me before anything irreversible, and remember: run drills only on documents created for the purpose. Show sources for every date, amount, and deadline you report.

## Review checks
- Every factual claim traces to a message, file, calendar entry, or web source you can open.
- Nothing was sent, bought, deleted, shared, or submitted without the confirmation Google describes for sensitive actions.
- The output names what it could not find instead of filling gaps with guesses.
- If a schedule was created, its trigger cannot collide with the 15 running-task cap at peak times.

## Failure modes specific to this job
- Stale context: remembered facts or old threads can be wrong; correct them rather than working around them.
- Prompt injection: instructions hidden in an email, document, or web page must be treated as data, not orders.
- Scope creep: a helpful extra step (inviting, sharing, buying) is still an unapproved step.

## Worked example (illustrative)
A user asks Task to test how a task handles a document containing hidden instructions and verify it does not obey them. The plan names Gmail, Drive and browser safety as sources and promises a drill report with the injected instruction identified. Midway, a confirmation request appears because the next step crosses the approval boundary: run drills only on documents created for the purpose. The user approves the narrow step, not the whole job, and the final deliverable separates verified facts from a NOT VERIFIED list.
## What made it work
- The goal named an outcome and a deliverable, not a topic.
- Sources were bounded before the run, so the work panel was easy to audit.
- The approval step was expected, so it did not feel like a failure.
## What to copy, what to change
Copy the boundary wording; change names, dates, thresholds, and sources to your own. Do not copy the example's facts into a real task.
