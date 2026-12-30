# Open WebUI — Timezone handling (scheduling-and-reminders)

[Open WebUI overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Open WebUI

Open WebUI is self-hosted AI assistant platform and chat interface for local and cloud models, with knowledge bases, tools and multi-user controls. This scheduling-and-reminders guide is written for that shape and ties directly to your connecting openai compatible apis work: use the documented surface, not a demo. Checked 2026-12-30; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current connecting openai compatible apis setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Store times with an explicit timezone, never bare local time.
2. Test across a daylight-saving change before trusting a series.
3. Show both zones when participants span regions.
4. Log the zone used for every firing.
5. Apply this with Open WebUI to your connecting openai compatible apis work first, on a low-stakes example, and keep the evidence before widening scope.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: not OSI open source since v0.6.6: the branding clause restricts rebranding above 50 users without an enterprise licence; do not describe it as plain BSD-3 or MIT.

## Evidence of done

- The timezone handling artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Not OSI open source since v0.6.6: the branding clause restricts rebranding above 50 users without an enterprise licence; do not describe it as plain BSD-3 or MIT
- Enterprise pricing is not published (custom quote) — NOT VERIFIED; budget holders must contact the vendor
- It is a large web application you must patch, back up and secure yourself; frequent releases and security advisories mean upgrade discipline is required
- Vendor claims are documented claims, not independent tests.
