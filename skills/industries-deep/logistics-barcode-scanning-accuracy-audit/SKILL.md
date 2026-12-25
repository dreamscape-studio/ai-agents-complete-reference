---
name: logistics-barcode-scanning-accuracy-audit
description: Audit barcode scanning accuracy and the workarounds that corrupt inventory data.
license: MIT
---

# Logistics Barcode Scanning Accuracy Audit

Category: industries-deep / logistics

## When to use
Use when the task is to audit barcode scanning accuracy and the workarounds that corrupt inventory data and a structured, evidence-based scanning accuracy audit is needed before deciding next steps.

## Inputs
- SKU, order, and shipment history
- scan transaction logs
- location accuracy checks
- label quality samples

## Steps
1. Collect and date-check scan transaction logs and location accuracy checks; list missing or stale items explicitly instead of assuming them.
2. Map the current state against scan compliance and inventory accuracy, separating measured values from estimates and naming the source of each.
3. Build the scanning accuracy audit section by section, showing calculations, assumptions, and units so another person can reproduce it.
4. Stress-test the draft against blaming scanners for labels nobody can read; record what would change the conclusion, and by how much.
5. Review the scanning accuracy audit with the decision owner, resolve conflicts between sources, and assign every open item an owner and date.
6. Issue the final scanning accuracy audit summary-first, with supporting detail after it and a dated trigger for the next review.

## Outputs
Scanning accuracy audit with assumptions, data sources, calculations or checks shown, open items with owners and dates, and a summary of decisions and next actions. Key measure: scan compliance and inventory accuracy.

## Limits and pitfalls
Operations planning only. Customs, export-control, dangerous-goods, and carrier-liability rules are jurisdiction-specific: confirm declarations and classifications with a licensed broker or the carrier before shipping. Specific pitfall: blaming scanners for labels nobody can read.
