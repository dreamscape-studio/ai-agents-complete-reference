# Customer feedback fixes — evidence pack

[OpenAI dots reference](../../README.md) | [Skills index](../README.md)

> Unofficial, original guidance for OpenAI dots, checked 2026-12-25. Product
> behaviour can change; where this page and official sources conflict, the
> official source wins. Unconfirmed product details are marked NOT VERIFIED.

## Purpose

Assemble an auditable evidence pack before a decision for customer feedback fixes with your dot. The dot works from your feedback channel and code repository via connected apps, watches for recurring requests and bug reports, and keeps you in control of merging code or publishing a release. This skill uses documented dots behaviour only: connected apps, scheduled checks, Activity review, Custom Rules, and approval before consequential action.

## Procedure

1. Ask the dot to gather the relevant records from your feedback channel and code repository via connected apps about recurring requests and bug reports, with links to each source.
2. Require a table: claim, source, date, and confidence; flag anything inferred rather than observed.
3. Ask what evidence would change the conclusion, and whether the dot looked for it.
4. Review the pack in Activity; open at least the load-bearing sources yourself.
5. Save the pack with the decision so a later reviewer can retrace it.

## Approval boundary

Evidence gathering is read-only. Acting on the evidence — especially merging code or publishing a release — needs separate approval.

## Verification

Spot-check two claims against their sources. If either fails, send the pack back with the correction in the task.

## Skill notes

- Name: `customer-feedback-fixes-evidence-pack`
- Surface: ChatGPT dot (desktop, web, or mobile); Slack where connected
- Keep the first run small; widen scope only after reviewing evidence in Activity.
