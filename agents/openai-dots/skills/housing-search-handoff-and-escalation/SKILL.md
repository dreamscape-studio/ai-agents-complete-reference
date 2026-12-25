# Housing search — handoff and escalation

[OpenAI dots reference](../../README.md) | [Skills index](../README.md)

> Unofficial, original guidance for OpenAI dots, checked 2026-12-25. Product
> behaviour can change; where this page and official sources conflict, the
> official source wins. Unconfirmed product details are marked NOT VERIFIED.

## Purpose

Define when the dot must stop and hand back to you for housing search with your dot. The dot works from listing sites the dot browses in its cloud browser, watches for homes matching budget, area, and pet rules, and keeps you in control of contacting an agent or booking a viewing. This skill uses documented dots behaviour only: connected apps, scheduled checks, Activity review, Custom Rules, and approval before consequential action.

## Procedure

1. List escalation triggers for housing search: missing data, conflicting sources, a deadline at risk, or any step toward contacting an agent or booking a viewing.
2. Tell the dot what a good escalation contains: what happened, options, recommendation, and what it has not done.
3. Set a response expectation: what the dot should do while waiting (pause, draft, or continue read-only work).
4. Test the path once with a deliberately ambiguous case and review the escalation quality.
5. Update Custom Rules from what you learn; rule changes need your approval.

## Approval boundary

Escalation is the safe failure mode. The dot must never resolve ambiguity by quietly choosing contacting an agent or booking a viewing.

## Verification

Review the first real escalation: did it arrive early enough, with options, and without unauthorised action?

## Skill notes

- Name: `housing-search-handoff-and-escalation`
- Surface: ChatGPT dot (desktop, web, or mobile); Slack where connected
- Keep the first run small; widen scope only after reviewing evidence in Activity.
