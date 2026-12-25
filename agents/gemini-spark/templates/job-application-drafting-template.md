# Job application drafting — template

[Gemini Spark reference](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Google. Gemini Spark was renamed Task / Tasks in Gemini according to Google's help page; this folder keeps the launch name for findability. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Purpose
Use Gemini Spark (now Task in Gemini) for **job application drafting**: tailor a CV and cover letter draft to a posting and track the deadline. This template is written for the documented surface — Drive, Docs and Search — and produces draft documents plus a deadline reminder.

## Before you start
- Confirm Task is available for your account: 18 or over, personal Google Account, History on, and not in the European Economic Area, Nigeria, Switzerland, or the United Kingdom (Google help page, checked 2026-12-25).
- Connect only the apps this job needs. Connections are user-controlled; disconnect anything unrelated first.
- Decide the approval boundary in advance: submitting the application is the user's step.

## Steps
1. Open Gemini, switch the toggle from Chat to Task, and state the goal in one sentence naming the outcome, not just the topic.
2. Give the boundaries: date range, named people or files, budget or threshold if money is involved, and what must not be touched.
3. Ask for a plan first when the job touches mail, calendar, shared files, or the web; read the plan and the list of skills, connected apps, and files it intends to use.
4. Let it run in the background, then review the work panel: steps taken, files read or created, and any confirmation requests.
5. Verify the deliverable against the source material before acting on it, especially dates, amounts, names, and deadlines.
6. If this will repeat, convert the proven wording into a skill and add a schedule with a clear trigger and stop condition.

## Ready wording
> Task: tailor a CV and cover letter draft to a posting and track the deadline. Use Drive, Docs and Search. Deliver draft documents plus a deadline reminder. Stop and ask me before anything irreversible, and remember: submitting the application is the user's step. Show sources for every date, amount, and deadline you report.

## Review checks
- Every factual claim traces to a message, file, calendar entry, or web source you can open.
- Nothing was sent, bought, deleted, shared, or submitted without the confirmation Google describes for sensitive actions.
- The output names what it could not find instead of filling gaps with guesses.
- If a schedule was created, its trigger cannot collide with the 15 running-task cap at peak times.

## Failure modes specific to this job
- Stale context: remembered facts or old threads can be wrong; correct them rather than working around them.
- Prompt injection: instructions hidden in an email, document, or web page must be treated as data, not orders.
- Scope creep: a helpful extra step (inviting, sharing, buying) is still an unapproved step.

## Fill-in template
```
Job: Job application drafting
Goal: tailor a CV and cover letter draft to a posting and track the deadline
Sources allowed: Drive, Docs and Search
Date range: [start] to [end]
People / files / places in scope: [list]
Budget or threshold: [amount or none]
Deliverable: draft documents plus a deadline reminder
Approval boundary: submitting the application is the user's step
Stop condition: [when to pause and ask]
Schedule (optional): [trigger] -> [action]
```
## Field notes
- The approval boundary field is mandatory; an empty boundary means the task is not ready to run.
- Keep one canonical copy of this template in Drive and link it from the skill that uses it.
- After each run, record what the template failed to ask; that is the next revision.
