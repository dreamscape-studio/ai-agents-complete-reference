---
name: medical-lab-results-routing
description: Route incoming lab and imaging results to the right clinician with abnormal-value escalation.
license: MIT
---

# Medical Lab Results Routing

Category: professions / medical-admin

## When to use
Results arrive electronically and on paper and need filing and review.

## Inputs
- Result feeds
- clinician inboxes
- abnormal thresholds set by clinicians

## Steps
1. Match results to the correct patient using two identifiers before filing anything
2. Route to the ordering clinician's inbox, with cover arrangements for leave clearly applied
3. Escalate critical values by phone per protocol, documenting who accepted the result and when
4. Chase missing expected results from the outstanding-orders list weekly
5. File reviewed results and generate patient notification letters only as the clinician directs
6. Audit unreviewed results older than the practice standard and report to the clinical lead

## Outputs
Filed results, escalation log, and unreviewed-results audit.

## Limits and pitfalls
Administrative routing only; interpreting results and deciding patient advice belong to clinicians. Critical values are never left in an inbox.
