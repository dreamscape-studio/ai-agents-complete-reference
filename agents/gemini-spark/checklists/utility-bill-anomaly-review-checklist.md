# Utility bill anomaly review checklist

[Gemini Spark reference](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Google. Gemini Spark was renamed Task / Tasks in Gemini according to Google's help page; this folder keeps the launch name for findability. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Purpose
Use Gemini Spark (now Task in Gemini) for **utility bill anomaly review**: compare past billing statements with a surprise bill and identify the likely cost driver by time of use. This checklist is written for the documented surface — Gmail, Drive and a signed-in utility portal — and produces a short explanation with the numbers that support it.

## Before you start
- Confirm Task is available for your account: 18 or over, personal Google Account, History on, and not in the European Economic Area, Nigeria, Switzerland, or the United Kingdom (Google help page, checked 2026-12-25).
- Connect only the apps this job needs. Connections are user-controlled; disconnect anything unrelated first.
- Decide the approval boundary in advance: sign-in happens through the browser takeover or Password Manager confirmation, never by pasting credentials into the thread.

## Steps
1. Open Gemini, switch the toggle from Chat to Task, and state the goal in one sentence naming the outcome, not just the topic.
2. Give the boundaries: date range, named people or files, budget or threshold if money is involved, and what must not be touched.
3. Ask for a plan first when the job touches mail, calendar, shared files, or the web; read the plan and the list of skills, connected apps, and files it intends to use.
4. Let it run in the background, then review the work panel: steps taken, files read or created, and any confirmation requests.
5. Verify the deliverable against the source material before acting on it, especially dates, amounts, names, and deadlines.
6. If this will repeat, convert the proven wording into a skill and add a schedule with a clear trigger and stop condition.

## Ready wording
> Task: compare past billing statements with a surprise bill and identify the likely cost driver by time of use. Use Gmail, Drive and a signed-in utility portal. Deliver a short explanation with the numbers that support it. Stop and ask me before anything irreversible, and remember: sign-in happens through the browser takeover or Password Manager confirmation, never by pasting credentials into the thread. Show sources for every date, amount, and deadline you report.

## Review checks
- Every factual claim traces to a message, file, calendar entry, or web source you can open.
- Nothing was sent, bought, deleted, shared, or submitted without the confirmation Google describes for sensitive actions.
- The output names what it could not find instead of filling gaps with guesses.
- If a schedule was created, its trigger cannot collide with the 15 running-task cap at peak times.

## Failure modes specific to this job
- Stale context: remembered facts or old threads can be wrong; correct them rather than working around them.
- Prompt injection: instructions hidden in an email, document, or web page must be treated as data, not orders.
- Scope creep: a helpful extra step (inviting, sharing, buying) is still an unapproved step.

## Checklist
- [ ] Eligibility checked: 18+, personal account, History on, supported country.
- [ ] Only needed apps connected for Gmail, Drive and a signed-in utility portal.
- [ ] Goal, date range, and deliverable written in one place.
- [ ] Approval boundary stated: sign-in happens through the browser takeover or Password Manager confirmation, never by pasting credentials into the thread.
- [ ] Plan reviewed before the run touches mail, calendar, shared files, or the web.
- [ ] Work panel inspected: steps, files, connected apps used.
- [ ] Dates, amounts, and names verified against sources.
- [ ] NOT VERIFIED items decided by a human, not silently accepted.
- [ ] Schedule, if any, has a trigger, a stop condition, and room under the 15-task cap.
- [ ] Skill updated with anything this run taught you.
