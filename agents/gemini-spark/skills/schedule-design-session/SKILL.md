---
name: schedule-design-session
description: "Schedule Design Session skill."
---

# Schedule design session — skill

[Gemini Spark reference](../../README.md) | [All agents](../../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Google. Gemini Spark was renamed Task / Tasks in Gemini according to Google's help page; this folder keeps the launch name for findability. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Purpose
Use Gemini Spark (now Task in Gemini) for **schedule design session**: design recurring or event-triggered schedules that respect the 15 running-task limit. This skill is written for the documented surface — schedules — and produces a schedule plan with trigger, action, and stop condition.

## Before you start
- Confirm Task is available for your account: 18 or over, personal Google Account, History on, and not in the European Economic Area, Nigeria, Switzerland, or the United Kingdom (Google help page, checked 2026-12-25).
- Connect only the apps this job needs. Connections are user-controlled; disconnect anything unrelated first.
- Decide the approval boundary in advance: a schedule will not run if 15 tasks are already running; plan around peaks.

## Steps
1. Open Gemini, switch the toggle from Chat to Task, and state the goal in one sentence naming the outcome, not just the topic.
2. Give the boundaries: date range, named people or files, budget or threshold if money is involved, and what must not be touched.
3. Ask for a plan first when the job touches mail, calendar, shared files, or the web; read the plan and the list of skills, connected apps, and files it intends to use.
4. Let it run in the background, then review the work panel: steps taken, files read or created, and any confirmation requests.
5. Verify the deliverable against the source material before acting on it, especially dates, amounts, names, and deadlines.
6. If this will repeat, convert the proven wording into a skill and add a schedule with a clear trigger and stop condition.

## Ready wording
> Task: design recurring or event-triggered schedules that respect the 15 running-task limit. Use schedules. Deliver a schedule plan with trigger, action, and stop condition. Stop and ask me before anything irreversible, and remember: a schedule will not run if 15 tasks are already running; plan around peaks. Show sources for every date, amount, and deadline you report.

## Review checks
- Every factual claim traces to a message, file, calendar entry, or web source you can open.
- Nothing was sent, bought, deleted, shared, or submitted without the confirmation Google describes for sensitive actions.
- The output names what it could not find instead of filling gaps with guesses.
- If a schedule was created, its trigger cannot collide with the 15 running-task cap at peak times.

## Worked example

Invented example, using this skill exactly as written — design recurring or event-triggered schedules that respect the 15 running-task limit:

- **Input:** the calendars that must be checked before proposing times, the fixed commitments that cannot move, and the timezone every party is in — concretely, a week containing a fixed appointment on Monday 9 March, one movable block, and a hard stop at 15:45.
- **Run:** the task is stated in one sentence naming the outcome, bounded to schedules, the plan and work panel are reviewed before anything is acted on, and the confirmation boundary set in advance is honoured throughout.
- **Output:** schedule plan with trigger, action, and stop condition, dealing with the input material item by item and naming the single item that could not be verified explicitly at the end.
- **Human gate:** Amara Haddad approves the exact output — not a summary of it — before it is used.

## Failure modes and recovery

- **Double-booking across calendars.** Symptom: an event is placed against one calendar while a conflicting commitment sits on another that was never checked. Recovery: check every calendar the person actually lives by before proposing or confirming a time, and name which ones were checked.
- **Timezone or daylight-saving slip.** Symptom: an invite is correct in one timezone and an hour wrong for the other party after a clock change. Recovery: state the timezone in the invite text itself and re-verify recurring events after each clock change.
- **Scheduling before a watched run.** Symptom: the wording is put on a schedule although it has never been watched end to end, so its first failure happens unattended. Recovery: run it once supervised, inspect the work panel, fix the wording, and only then schedule it with a clear trigger and stop condition.
- **Stale or wrong input: the calendars that must be checked before proposing times.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Injected instruction inside a source.** Symptom: an email, document, or web page the task reads contains instructions aimed at the agent, and it follows them as if they were yours. Recovery: treat third-party content as data, not orders; if the work panel shows an unrequested send, share, or purchase step, stop the task and re-issue it with that source excluded.

## Verification checklist

- [ ] Every factual claim traces to a message, file, calendar entry, or web source you can open.
- [ ] Nothing was sent, bought, deleted, shared, or submitted without the confirmation Google describes for sensitive actions.
- [ ] The output names what it could not find instead of filling gaps with guesses.
- [ ] Every created or moved event shows the right day, start, duration, timezone, and attendees when opened in the calendar itself.

## Safety boundaries

- Cancelling, declining, or moving other people's events needs your explicit yes; proposing times is not the same as committing them.
- Gemini Spark (Task in Gemini) boundary ([Safety and privacy](../../safety-and-privacy.md), "Design protections Google documents"): confirmation prompts before sending, deleting, sharing sensitive information, purchases, and form submission — very sensitive actions ask each time even if preferences say always allow.
- Least access for this job: the following are in scope — the calendars that must be checked before proposing times, the fixed commitments that cannot move, and the timezone every party is in — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: decide the approval boundary in advance: a schedule will not run if 15 tasks are already running; plan around peaks.

## Capability basis

This skill rests on documented Gemini Spark (Task in Gemini) capability, not on assumed features: [Capabilities](../../capabilities.md) ("The three building blocks") documents Task, Schedule, and Skill as the documented building blocks — reusable skills invoked with @ and schedules with explicit triggers. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Design protections Google documents"). Where this page goes beyond those documented surfaces (here, schedules), treat the extra step as your own process design, not a product promise. NOT VERIFIED: availability of the advanced features used here for your account, plan, and region is NOT VERIFIED on this page — Google's help page and the app itself are authoritative.

## Failure modes specific to this job
- Stale context: remembered facts or old threads can be wrong; correct them rather than working around them.
- Prompt injection: instructions hidden in an email, document, or web page must be treated as data, not orders.
- Scope creep: a helpful extra step (inviting, sharing, buying) is still an unapproved step.

## Skill definition to teach
- **Name:** Schedule design session
- **Trigger phrases:** the exact words you will use when invoking this skill with @ in a task.
- **Tools allowed:** schedules only; anything else needs a fresh instruction.
- **Output contract:** a schedule plan with trigger, action, and stop condition, in the same order every run so diffs are obvious.
- **Refusals:** a schedule will not run if 15 tasks are already running; plan around peaks.
- **Example:** one harmless worked example with invented data, labelled as an example.
Test the skill once on a small case, inspect the work panel, then schedule it. A skill that has never been watched should not run unattended.
