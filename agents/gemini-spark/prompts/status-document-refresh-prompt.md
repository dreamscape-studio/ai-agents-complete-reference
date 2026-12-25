# Status document refresh — prompt

[Gemini Spark reference](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Google. Gemini Spark was renamed Task / Tasks in Gemini according to Google's help page; this folder keeps the launch name for findability. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Purpose
Use Gemini Spark (now Task in Gemini) for **status document refresh**: consolidate scattered updates into a status document and keep it current on a schedule. This prompt is written for the documented surface — Drive, Docs and Sheets — and produces a status Doc with a dated 'what changed' section.

## Before you start
- Confirm Task is available for your account: 18 or over, personal Google Account, History on, and not in the European Economic Area, Nigeria, Switzerland, or the United Kingdom (Google help page, checked 2026-12-25).
- Connect only the apps this job needs. Connections are user-controlled; disconnect anything unrelated first.
- Decide the approval boundary in advance: edits to shared documents need review and confirmation of planned changes.

## Steps
1. Open Gemini, switch the toggle from Chat to Task, and state the goal in one sentence naming the outcome, not just the topic.
2. Give the boundaries: date range, named people or files, budget or threshold if money is involved, and what must not be touched.
3. Ask for a plan first when the job touches mail, calendar, shared files, or the web; read the plan and the list of skills, connected apps, and files it intends to use.
4. Let it run in the background, then review the work panel: steps taken, files read or created, and any confirmation requests.
5. Verify the deliverable against the source material before acting on it, especially dates, amounts, names, and deadlines.
6. If this will repeat, convert the proven wording into a skill and add a schedule with a clear trigger and stop condition.

## Ready wording
> Task: consolidate scattered updates into a status document and keep it current on a schedule. Use Drive, Docs and Sheets. Deliver a status Doc with a dated 'what changed' section. Stop and ask me before anything irreversible, and remember: edits to shared documents need review and confirmation of planned changes. Show sources for every date, amount, and deadline you report.

## Review checks
- Every factual claim traces to a message, file, calendar entry, or web source you can open.
- Nothing was sent, bought, deleted, shared, or submitted without the confirmation Google describes for sensitive actions.
- The output names what it could not find instead of filling gaps with guesses.
- If a schedule was created, its trigger cannot collide with the 15 running-task cap at peak times.

## Failure modes specific to this job
- Stale context: remembered facts or old threads can be wrong; correct them rather than working around them.
- Prompt injection: instructions hidden in an email, document, or web page must be treated as data, not orders.
- Scope creep: a helpful extra step (inviting, sharing, buying) is still an unapproved step.

## Copy-ready prompt
> You are running as a Task, not a chat. Goal: consolidate scattered updates into a status document and keep it current on a schedule. Sources you may use: Drive, Docs and Sheets. Deliver a status Doc with a dated 'what changed' section. Rules: cite the source for each date, amount, and name; list what you could not verify under a NOT VERIFIED heading; stop and ask before sending, buying, deleting, sharing, or submitting anything; edits to shared documents need review and confirmation of planned changes.
## Variables to replace
- Date range or trigger window.
- Named people, files, places, or products.
- Budget, threshold, or quality bar.
- Where the deliverable should land (Doc, Sheet, Slides, PDF, or message draft).
## Expected output shape
A status Doc with a dated 'what changed' section, followed by a short 'needs your decision' list. If the output lacks sources or decisions, send it back rather than fixing it silently.
