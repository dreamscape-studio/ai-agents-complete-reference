---
name: legal-billing-narrative-cleanup
description: Clean time-entry narratives into client-ready billing descriptions without changing amounts.
license: MIT
---

# Legal Billing Narrative Cleanup

Category: professions / legal-admin

## When to use
Draft invoices contain vague, privileged, or inconsistent time narratives.

## Inputs
- Draft invoice
- time entries
- engagement billing terms

## Steps
1. Replace vague entries ('work on file') with the specific task, document, and counterpart where the entry supports it
2. Strip privileged strategy detail and internal comments from client-facing narratives
3. Standardise names, matter references, and date formats across all entries
4. Check totals, rates, disbursements, and tax treatment against the engagement letter before issue
5. Flag duplicate or overlapping entries for the fee-earner to confirm rather than deleting them
6. Keep the original draft so any narrative change can be audited later

## Outputs
Client-ready invoice draft, flagged entries list, and retained original.

## Limits and pitfalls
Never change hours, rates, or write-offs without fee-earner approval; billing narratives must remain truthful records of work done.
