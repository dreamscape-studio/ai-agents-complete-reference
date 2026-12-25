---
name: medical-billing-coding-review
description: Review charge capture for missing, duplicated, or mismatched billing codes before claim submission.
license: MIT
---

# Medical Billing Coding Review

Category: professions / medical-admin

## When to use
Encounters are ready for billing and need a pre-submission check.

## Inputs
- Encounter notes
- charge sheet
- payer rules

## Steps
1. Confirm every documented service has a charge and every charge has supporting documentation
2. Check diagnosis pointers link each procedure to a documented reason for the visit
3. Flag unbundling risks and modifier needs for a certified coder to decide
4. Verify provider, place-of-service, and date fields match the encounter record
5. Hold claims with missing signatures or incomplete notes and route them back with a specific query
6. Log denial-prone patterns weekly so documentation training targets real causes

## Outputs
Clean claim batch, held-claim queries, and pattern log.

## Limits and pitfalls
Coding decisions require certified coders and clinician documentation; never code from assumption or to maximise payment.
