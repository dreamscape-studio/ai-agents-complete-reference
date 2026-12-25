---
name: side-business-admin
description: "Side Business Admin skill."
---

# Side business admin helper — skill

[Gemini Spark reference](../../README.md) | [All agents](../../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Google. Gemini Spark was renamed Task / Tasks in Gemini according to Google's help page; this folder keeps the launch name for findability. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Purpose
Use Gemini Spark (now Task in Gemini) for **side business admin helper**: log orders, draft customer replies, and summarise weekly sales from connected records. This skill is written for the documented surface — Gmail, Sheets and connected tools — and produces a weekly admin summary and draft replies.

## Before you start
- Confirm Task is available for your account: 18 or over, personal Google Account, History on, and not in the European Economic Area, Nigeria, Switzerland, or the United Kingdom (Google help page, checked 2026-12-25).
- Connect only the apps this job needs. Connections are user-controlled; disconnect anything unrelated first.
- Decide the approval boundary in advance: customer messages and refunds stay approval-gated.

## Steps
1. Open Gemini, switch the toggle from Chat to Task, and state the goal in one sentence naming the outcome, not just the topic.
2. Give the boundaries: date range, named people or files, budget or threshold if money is involved, and what must not be touched.
3. Ask for a plan first when the job touches mail, calendar, shared files, or the web; read the plan and the list of skills, connected apps, and files it intends to use.
4. Let it run in the background, then review the work panel: steps taken, files read or created, and any confirmation requests.
5. Verify the deliverable against the source material before acting on it, especially dates, amounts, names, and deadlines.
6. If this will repeat, convert the proven wording into a skill and add a schedule with a clear trigger and stop condition.

## Ready wording
> Task: log orders, draft customer replies, and summarise weekly sales from connected records. Use Gmail, Sheets and connected tools. Deliver a weekly admin summary and draft replies. Stop and ask me before anything irreversible, and remember: customer messages and refunds stay approval-gated. Show sources for every date, amount, and deadline you report.

## Review checks
- Every factual claim traces to a message, file, calendar entry, or web source you can open.
- Nothing was sent, bought, deleted, shared, or submitted without the confirmation Google describes for sensitive actions.
- The output names what it could not find instead of filling gaps with guesses.
- If a schedule was created, its trigger cannot collide with the 15 running-task cap at peak times.

## Worked example

One concrete run, with invented data, of the job above — log orders, draft customer replies, and summarise weekly sales from connected records:

- **Input:** the account, seat, or usage page as it stands today, the named owner for this decision, and the current settings or membership list to diff against — concretely, an access list for Bluepeak Studio as of Thursday 21 May, naming nine people, one of whom left last month.
- **Run:** the task is stated in one sentence naming the outcome, bounded to Gmail, Sheets and connected tools, the plan and work panel are reviewed before anything is acted on, and the confirmation boundary set in advance is honoured throughout.
- **Output:** weekly admin summary and draft replies, dealing with the input material item by item and naming the single item that could not be verified explicitly at the end.
- **Human gate:** nothing leaves this run until David Chen has checked the output against the source material named under Input.

## Failure modes and recovery

- **Stale access nobody revoked.** Symptom: a person or tool that no longer needs access still has it, because removal depended on someone remembering. Recovery: diff the current access list against the intended one, revoke the difference, and re-check after revoking rather than trusting the click.
- **Scope in words, not in fact.** Symptom: a boundary described in instructions is treated as isolation, while the underlying account, files, or sign-ins are still shared. Recovery: verify the boundary in the product's own settings and sharing lists; where the product cannot enforce it, say so plainly.
- **Scheduling before a watched run.** Symptom: the wording is put on a schedule although it has never been watched end to end, so its first failure happens unattended. Recovery: run it once supervised, inspect the work panel, fix the wording, and only then schedule it with a clear trigger and stop condition.
- **Stale or wrong input: the account, seat, or usage page as it stands today.** Symptom: the output is internally consistent but rests on a superseded version of this input, so every conclusion inherits the error. Recovery: re-pull this input from its source, diff it against what the run used, and re-run rather than patching the output by hand.
- **Injected instruction inside a source.** Symptom: an email, document, or web page the task reads contains instructions aimed at the agent, and it follows them as if they were yours. Recovery: treat third-party content as data, not orders; if the work panel shows an unrequested send, share, or purchase step, stop the task and re-issue it with that source excluded.

## Verification checklist

- [ ] Every factual claim traces to a message, file, calendar entry, or web source you can open.
- [ ] Nothing was sent, bought, deleted, shared, or submitted without the confirmation Google describes for sensitive actions.
- [ ] The output names what it could not find instead of filling gaps with guesses.
- [ ] The final access, membership, or settings list is read back from the product itself and matches the intended list name by name.

## Safety boundaries

- Passwords, one-time codes, and recovery keys never enter a chat, brief, or shared file; sign-in steps that need the human stay with the human.
- Gemini Spark (Task in Gemini) boundary ([Safety and privacy](../../safety-and-privacy.md), "Design protections Google documents"): built-in safety checks pause before sharing health, financial, or government-ID information with a website or connected app, and confirmation prompts precede purchases and financial transactions.
- Least access for this job: the following are in scope — the account, seat, or usage page as it stands today, the named owner for this decision, and the current settings or membership list to diff against — and anything else the agent can reach stays untouched and unquoted.
- Skill-specific guardrail, restated as a boundary: decide the approval boundary in advance: customer messages and refunds stay approval-gated.

## Capability basis

This skill rests on documented Gemini Spark (Task in Gemini) capability, not on assumed features: [Capabilities](../../capabilities.md) ("Workspace actions (help page)") documents documented Gmail, Calendar, Drive, Docs, Sheets, Slides, Keep, and Google Tasks actions, with confirmation before sensitive steps. The matching safety limits are in [Safety and privacy](../../safety-and-privacy.md) ("Design protections Google documents"). Where this page goes beyond those documented surfaces (here, Gmail, Sheets and connected tools), treat the extra step as your own process design, not a product promise. NOT VERIFIED: availability of the advanced features used here for your account, plan, and region is NOT VERIFIED on this page — Google's help page and the app itself are authoritative.

## Failure modes specific to this job
- Stale context: remembered facts or old threads can be wrong; correct them rather than working around them.
- Prompt injection: instructions hidden in an email, document, or web page must be treated as data, not orders.
- Scope creep: a helpful extra step (inviting, sharing, buying) is still an unapproved step.

## Skill definition to teach
- **Name:** Side business admin helper
- **Trigger phrases:** the exact words you will use when invoking this skill with @ in a task.
- **Tools allowed:** Gmail, Sheets and connected tools only; anything else needs a fresh instruction.
- **Output contract:** a weekly admin summary and draft replies, in the same order every run so diffs are obvious.
- **Refusals:** customer messages and refunds stay approval-gated.
- **Example:** one harmless worked example with invented data, labelled as an example.
Test the skill once on a small case, inspect the work panel, then schedule it. A skill that has never been watched should not run unattended.
