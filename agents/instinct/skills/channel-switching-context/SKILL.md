---
name: channel-switching-context
description: "Instinct skill: Switching channels without losing context. You start by text and continue by phone, or move between Signal, Telegram, and the app."
---

# Instinct skill: Switching channels without losing context

[Instinct overview](../../README.md) | [Capabilities](../../capabilities.md) | [Channels and integrations](../../channels-and-integrations.md) | [Pricing and limits](../../pricing-and-limits.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Instinct or Spear Street Technology, Inc. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## When to use this

You start by text and continue by phone, or move between Signal, Telegram, and the app.

## Inputs to gather first

- Channels you use
- Which is primary
- What must carry across

## Workflow

1. Keeping context across supported channels is documented, but test it: start a harmless task on one channel and continue on another
2. Check the agent recalls constraints, not just the topic
3. Name your primary channel for approvals
4. Keep approvals on one channel so the record is findable

## Approval gate

If context drops between channels, restate constraints; an approval given on a forgotten constraint is not informed.

## Evidence of done

Verified context carry-over and a designated approval channel

## Instinct-specific notes

Instinct is text and phone first: text messaging, phone calls, Signal, Telegram, RCS, iOS and Android apps, and a web workspace at app.instinct.com are documented. WhatsApp availability became geographically restricted in December 2026 and the exact current country list is NOT VERIFIED, so confirm your channel works before depending on it for anything time-critical and keep a fallback channel.

## Failure handling

If the reply lacks evidence, restate the gate and ask for the missing reference, total, or confirmation before proceeding. If the task fails, ask what was tried, where it stopped, and what money or messages were affected; do not retry a payment or booking without your approval.


---

[Back to skills index](../../skills/README.md) | [Instinct overview](../../README.md)
