# Lindy — Clinic appointment phone line

[Lindy overview](../README.md) | [examples index](../examples/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Illustrative example written for this reference, based on documented Lindy capabilities (Slack/Teams teammate, connected inbox/calendar/CRM/documents, meeting notes, phone, routines, approvals). It is not a vendor case study and results are not verified.

## Setup

A clinic uses Lindy's number for booking calls; HIPAA boundary checked first.

## Flow

1. Plan/BAA status verified before any health data — without Enterprise+BAA, script takes messages only
2. Identity check before rescheduling
3. Written confirmation after each call
4. Call summaries to front desk

## Outcome in the illustration

Bookings handled after hours within a bounded script.

## Lesson

The BAA boundary decided the script, not convenience. In every variant the approval gate sits before the external send, spend, or record write — that is the Lindy pattern worth copying, whatever the industry.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
