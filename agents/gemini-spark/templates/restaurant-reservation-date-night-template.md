# Restaurant reservation planning — template

[Gemini Spark reference](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Google. Gemini Spark was renamed Task / Tasks in Gemini according to Google's help page; this folder keeps the launch name for findability. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Purpose
Use Gemini Spark (now Task in Gemini) for **restaurant reservation planning**: find tables matching cuisine, area, and time window and reserve only after approval. This template is written for the documented surface — OpenTable and Calendar — and produces a reservation summary or a shortlist if nothing fits.

## Before you start
- Confirm Task is available for your account: 18 or over, personal Google Account, History on, and not in the European Economic Area, Nigeria, Switzerland, or the United Kingdom (Google help page, checked 2026-12-25).
- Connect only the apps this job needs. Connections are user-controlled; disconnect anything unrelated first.
- Decide the approval boundary in advance: state party size, dietary needs, and cancellation terms before booking.

## Steps
1. Open Gemini, switch the toggle from Chat to Task, and state the goal in one sentence naming the outcome, not just the topic.
2. Give the boundaries: date range, named people or files, budget or threshold if money is involved, and what must not be touched.
3. Ask for a plan first when the job touches mail, calendar, shared files, or the web; read the plan and the list of skills, connected apps, and files it intends to use.
4. Let it run in the background, then review the work panel: steps taken, files read or created, and any confirmation requests.
5. Verify the deliverable against the source material before acting on it, especially dates, amounts, names, and deadlines.
6. If this will repeat, convert the proven wording into a skill and add a schedule with a clear trigger and stop condition.

## Ready wording
> Task: find tables matching cuisine, area, and time window and reserve only after approval. Use OpenTable and Calendar. Deliver a reservation summary or a shortlist if nothing fits. Stop and ask me before anything irreversible, and remember: state party size, dietary needs, and cancellation terms before booking. Show sources for every date, amount, and deadline you report.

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
Job: Restaurant reservation planning
Goal: find tables matching cuisine, area, and time window and reserve only after approval
Sources allowed: OpenTable and Calendar
Date range: [start] to [end]
People / files / places in scope: [list]
Budget or threshold: [amount or none]
Deliverable: a reservation summary or a shortlist if nothing fits
Approval boundary: state party size, dietary needs, and cancellation terms before booking
Stop condition: [when to pause and ask]
Schedule (optional): [trigger] -> [action]
```
## Field notes
- The approval boundary field is mandatory; an empty boundary means the task is not ready to run.
- Keep one canonical copy of this template in Drive and link it from the skill that uses it.
- After each run, record what the template failed to ask; that is the next revision.
