# Lindy — Ad-spend guardrail

[Lindy overview](../README.md) | [examples index](../examples/README.md) | [Capabilities](../capabilities.md) | [Safety and privacy](../safety-and-privacy.md)

> Illustrative example written for this reference, based on documented Lindy capabilities (Slack/Teams teammate, connected inbox/calendar/CRM/documents, meeting notes, phone, routines, approvals). It is not a vendor case study and results are not verified.

## Setup

A growth lead caps daily spend across accounts.

## Flow

1. Daily read of spend vs cap
2. Pace projection alerts past threshold
3. Recommendation drafted, budget unchanged
4. Human decides and decision logged

## Outcome in the illustration

Overspend caught same-day instead of month-end.

## Lesson

Alert carried data timestamp because attribution lags. In every variant the approval gate sits before the external send, spend, or record write — that is the Lindy pattern worth copying, whatever the industry.

---

Unofficial community reference, checked against the Lindy pages in this section (2026-12-25). Original writing under the repository MIT licence. Vendor claims are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Official pricing pages conflicted on the check date — see [pricing and limits](../pricing-and-limits.md) and verify in workspace Billing/checkout before paying.
