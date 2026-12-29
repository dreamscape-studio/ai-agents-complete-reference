# Gemini Spark — Stale context sweep (context-engineering)

[Gemini Spark overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Gemini Spark

Gemini Spark is managed cloud personal agent inside the Gemini app (mobile, Mac, web). This context-engineering guide is written for that shape and ties directly to your client enquiry logger work: use the documented surface, not a demo. Checked 2026-12-29; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current client enquiry logger setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. List facts older than their review date.
2. Verify, update or delete each one explicitly.
3. Check summaries for facts deleted at the source.
4. Schedule the next sweep before closing this one.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: up to 15 tasks running at a given time; a schedule will not run while 15 are already running..

## Evidence of done

- The stale context sweep artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Up to 15 tasks running at a given time; a schedule will not run while 15 are already running.
- Compute-based usage limits factor in prompt complexity, features used, and chat length; limits refresh every five hours until a weekly cap (May 2026 subscription post) and increase with higher subscriptions.
- Eligibility: 18+, personal Google Account, History on; excluded regions as above.
- Vendor claims are documented claims, not independent tests.
