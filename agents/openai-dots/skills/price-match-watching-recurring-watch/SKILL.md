# Price-match watching — recurring watch

[OpenAI dots reference](../../README.md) | [Skills index](../README.md)

> Unofficial, original guidance for OpenAI dots, checked 2026-12-25. Product
> behaviour can change; where this page and official sources conflict, the
> official source wins. Unconfirmed product details are marked NOT VERIFIED.

## Purpose

Set up a scheduled, read-only watch with a silence rule for price-match watching with your dot. The dot works from purchase confirmations in email and the store policy page, watches for price drops inside a price-match window, and keeps you in control of contacting the store or requesting a refund. This skill uses documented dots behaviour only: connected apps, scheduled checks, Activity review, Custom Rules, and approval before consequential action.

## Procedure

1. Ask the dot to check purchase confirmations in email and the store policy page on a fixed schedule for price drops inside a price-match window; review the saved task in Scheduled.
2. Define the trigger precisely: threshold, keyword, sender, or change that counts.
3. Require silence when nothing changes, and a single consolidated update when something does.
4. Keep the watch read-only; any follow-up action needs your approval under your Custom Rules.
5. Set a review date to pause or delete the watch so it does not run forever by inertia.

## Approval boundary

A watch may read and report. It must not message third parties, spend, or change shared content without approval.

## Verification

After the first two runs, compare the dot's report against the source yourself; check for missed items and false alarms.

## Skill notes

- Name: `price-match-watching-recurring-watch`
- Surface: ChatGPT dot (desktop, web, or mobile); Slack where connected
- Keep the first run small; widen scope only after reviewing evidence in Activity.
