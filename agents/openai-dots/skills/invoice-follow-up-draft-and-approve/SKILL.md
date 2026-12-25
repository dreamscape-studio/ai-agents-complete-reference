# Invoice follow-up — draft and approve

[OpenAI dots reference](../../README.md) | [Skills index](../README.md)

> Unofficial, original guidance for OpenAI dots, checked 2026-12-25. Product
> behaviour can change; where this page and official sources conflict, the
> official source wins. Unconfirmed product details are marked NOT VERIFIED.

## Purpose

Produce drafts that wait for your sign-off for invoice follow-up with your dot. The dot works from email and your invoicing records, watches for unpaid or forgotten invoices, and keeps you in control of sending an invoice or payment reminder. This skill uses documented dots behaviour only: connected apps, scheduled checks, Activity review, Custom Rules, and approval before consequential action.

## Procedure

1. Give the dot your template or a past example you approved, plus the facts from email and your invoicing records.
2. Ask for the draft plus a short note on choices it made and facts it could not confirm.
3. Review names, amounts, dates, and recipients against the source evidence shown.
4. Approve, edit, or reject in the task; your edits teach the dot your standard for invoice follow-up.
5. Only after explicit approval may the dot proceed to sending an invoice or payment reminder; approval covers that instance only.

## Approval boundary

Drafting is free; sending an invoice or payment reminder always waits for explicit approval naming the recipient and content.

## Verification

Check the final sent/published version matches the approved draft; ask the dot to confirm with a link or copy.

## Skill notes

- Name: `invoice-follow-up-draft-and-approve`
- Surface: ChatGPT dot (desktop, web, or mobile); Slack where connected
- Keep the first run small; widen scope only after reviewing evidence in Activity.
