# Fambot — Codebase onboarding (coding-and-development)

[Fambot overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Fambot

Fambot is family-logistics AI assistant for parents; email/calendar reader with daily text digest. Beta product. This coding-and-development guide is written for that shape and ties directly to your bake sale and contribution items work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current bake sale and contribution items setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Map the entry points, build command and test command before changing anything.
2. Read the README, contribution guide and recent commits for local conventions.
3. Trace one real request or feature end to end and note the files it touches.
4. Write down open questions and verify each against code, not assumptions.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: beta product launched September 2026; pricing, limits and features can change before general availability.

## Evidence of done

- The codebase onboarding artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Beta product launched September 2026; pricing, limits and features can change before general availability
- Integration scope narrow or unclear: FAQ says Gmail/Google Calendar today, other material names more — NOT VERIFIED which is live for a new user
- Read-only posture: will not send email for you or edit calendar without permission; less autonomous than general agents
- Vendor claims are documented claims, not independent tests.
