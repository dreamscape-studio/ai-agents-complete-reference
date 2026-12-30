# Delphi — Reminder design (scheduling-and-reminders)

[Delphi overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Delphi

Delphi is hosted Digital Mind: an expert digital twin and public knowledge network reached by chat and voice. This scheduling-and-reminders guide is written for that shape and ties directly to your webhook event design work: use the documented surface, not a demo. Checked 2026-12-30; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current webhook event design setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Name what fires, when, in which timezone, and who receives it.
2. Write the reminder text so it still makes sense weeks later.
3. Decide the repeat rule before the first firing, not after.
4. Test one firing end to end on the real device.
5. Apply this with Delphi to your webhook event design work first, on a low-stakes example, and keep the evidence before widening scope.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: primarily an audience-facing representation of a person, not a general task-performing personal assistant.

## Evidence of done

- The reminder design artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Primarily an audience-facing representation of a person, not a general task-performing personal assistant
- Own-channel deployment is expensive: the first Premium tier is $5,000/year with no monthly option
- SMS and WhatsApp are restricted to the tailored Immortal tier
- Vendor claims are documented claims, not independent tests.
