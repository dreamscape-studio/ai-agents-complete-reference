---
name: sales-crm-hygiene-audit
description: "Audit CRM data quality: duplicates, stale deals, missing next steps."
license: MIT
---

# CRM Hygiene Audit

Category: professions / sales

## When to use
Forecasts and marketing suffer from poor CRM data.

## Inputs
- CRM export
- data standards
- pipeline reports

## Steps
1. Measure completeness of key fields: contact, value, stage, close date, next step
2. Detect duplicate accounts and contacts with matching rules and merge carefully
3. Flag stale opportunities and accounts with no activity beyond the agreed window
4. Check consent and lawful basis fields for marketing contacts
5. Assign cleanup actions to owners with deadlines and re-audit after
6. Publish data-entry standards so new records stay clean without repeat audits

## Outputs
Data-quality report with cleanup actions.

## Limits and pitfalls
CRM holds personal data; merges and deletions must respect privacy rights and retention rules.
