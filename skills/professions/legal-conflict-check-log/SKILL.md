---
name: legal-conflict-check-log
description: Run and log conflict-of-interest searches for new matters and new parties.
license: MIT
---

# Legal Conflict Check Log

Category: professions / legal-admin

## When to use
A new client, opponent, or related party is added to any matter.

## Inputs
- Party names and aliases
- former-client register
- current matter list

## Steps
1. Search full names, trading names, former names, and known aliases, recording each search term used
2. Search both current and archived matters, including matters closed within the firm's retention period
3. Record hits with matter numbers and let a lawyer decide materiality; do not clear hits administratively
4. Re-run the check whenever a new party, witness company, or funder joins the matter
5. Store the log with date, searcher, databases searched, and result for audit
6. Escalate any possible conflict the same day and pause file opening until cleared in writing

## Outputs
Conflict search log with terms, hits, and clearance decision.

## Limits and pitfalls
Administrative searching cannot judge whether a conflict is waivable; that decision belongs to a qualified lawyer under local ethics rules.
