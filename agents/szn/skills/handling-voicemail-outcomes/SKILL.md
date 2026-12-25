---
name: szn-handling-voicemail-outcomes
description: Handle voicemail outcomes from szn calls with szn. Use when a call ends in voicemail and the task stalls. Approval-gated, evidence-checked, unofficial reference.
---

# Handle voicemail outcomes from szn calls

[szn overview](../../README.md) | [Skills index](../README.md) | [Capabilities](../../capabilities.md) | [Safety and privacy](../../safety-and-privacy.md) | [Sources](../../sources.md)

> Unofficial community reference (MIT, original writing), checked 2026-12-25. Not affiliated with szn or its maker. Documented claims are not independently tested performance; unconfirmed items are marked NOT VERIFIED.

## When to use this

Use this when a call ends in voicemail and the task stalls. Grounding: szn is documented as an early-preview, invitation-gated, messaging-first representative (initially iMessage) with its own name, email address and phone number, meant to contact third parties by phone, email and text and to help with scheduling, bookings, purchases, follow-ups and monitoring.

## Inputs you provide

- Message wording
- Callback number
- Retry window
- Maximum attempts
- The deadline or review date, with time zone stated explicitly
- What must never happen without your explicit approval

## Steps

1. Write the inputs above in one place first; do not drip-feed corrections after work has started.
2. Work the core step: Leave one clear message, log the attempt, and retry inside the window up to the cap.
3. Have szn read back its understanding — names, dates, amounts and recipients — before any outward step, and correct it in the same thread or record.
4. Pause at the approval gate below, decide on the exact item shown, then let the final step proceed.
5. Check the evidence below against the source (the business, calendar, account or document itself), not against the summary, and log the outcome where you keep your own records.

## Approval gate

The following must not happen without your explicit approval: leaving detailed personal information on voicemail. A vague "sounds good" is not approval; approval names the item, the recipient and, where money or time is committed, the total and the date. If approval cannot be obtained in time, the correct outcome is a report of options, not a guess.

## Evidence of completion

An attempt log with times and message wording. If that evidence cannot be produced or checked independently, treat the task as not done, however fluent the summary sounds.

## Worked example

Illustrative, not a transcript. Situation: a former colleague has not replied in 6 days and one polite follow-up is due, not a campaign. The skill's job here: Use this when a call ends in voicemail and the task stalls.

- **Input you send szn:** "Handle voicemail outcomes from szn calls. I am giving you: Message wording; Callback number; Retry window; Maximum attempts. Constraints: deadline Thursday 21 January 2027, and stop for my approval of the exact wording and recipient before contacting anyone. Report back with evidence I can check, not just a summary."
- **What happens:** You state the goal, constraints and approval point in the thread; szn reads back names, dates and amounts before any outward step, and pauses at the approval gate for your explicit yes. The hard gate here: leaving detailed personal information on voicemail must not happen without your explicit approval.
- **Output you should get back:** An attempt log with times and message wording. In this example that means the exact sent copy with timestamp and recipient, filed where you can re-check it without reopening the thread.
- **What would make it wrong:** a summary saying "they agreed" with no sent copy, no named person and no date.

## Failure modes and recovery

- **Promise without a name:** "they said yes" but nobody identifiable promised anything. Recovery: require the name of who agreed and written confirmation for anything that commits money or time.
- **Wrong recipient:** a similar name or old number gets the message. Recovery: confirm the exact address/number in the brief and check it on the sent copy.
- **Tone escalation:** persistence reads as pressure and a former colleague disengages or opts out. Recovery: cap attempts in advance, space them, and stop at the first refusal or STOP.
- **Gate bypass:** leaving detailed personal information on voicemail happens before you approve, because the thread sounded agreeable. Recovery: restate the gate as a standing rule ("a vague sounds-good is not approval"), undo what can be undone immediately, and require approval naming the item, recipient and total/date next time.

## Verification checklist

- [ ] The evidence named above exists and you opened it yourself: an attempt log with times and message wording.
- [ ] The sent copy matches the approved wording and the exact recipient.
- [ ] Any commitment has a named person, a date and a written confirmation.
- [ ] The read-back matches your inputs exactly: Message wording; Callback number; Retry window.
- [ ] The outcome, cost/credits if reported, and any rule you changed are logged outside the thread.

## Safety boundaries

- Consent is per channel: permission to email is not permission to call or text.
- Never send secrets, codes or full account details to a third party through the agent.
- Call recordings, transcripts, messages and task history are retained until task/account deletion (documented); share accordingly.

## Capability grounding

This skill relies on contacting businesses and third parties by phone, email and text on your behalf (documented in the official privacy policy); see [capabilities](../../capabilities.md) and [safety and privacy](../../safety-and-privacy.md). Limit: country eligibility, usage caps and pricing are NOT VERIFIED in sources checked 2026-12-25. Treat any capability not visible in your account as unavailable, not as a soft yes, and test on a low-stakes run before trusting it with money, accounts or deadlines.

## Limits and NOT VERIFIED

Voicemail may be transcribed by third parties; keep messages minimal. Pricing, country eligibility, usage caps and spending/approval rules were NOT VERIFIED in sources checked 2026-12-25, and the iMessage connection method is not publicly documented; treat any capability not visible in your account as unavailable, not as a soft yes. Where this page and official sources conflict, the official source wins; see [sources](../../sources.md) and [pricing and limits](../../pricing-and-limits.md).
