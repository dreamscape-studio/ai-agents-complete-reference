---
name: agri-precision-yield-map-cleaning-analysis
description: "Clean yield-monitor data: calibration, lag, overlaps, and outlier passes."
license: MIT
---

# Agri Precision Yield Map Cleaning Analysis

Category: industries-deep / precision-agriculture

## When to use
Use when the task is to clean yield-monitor data: calibration, lag, overlaps, and outlier passes and a structured, evidence-based cleaned yield map with cleaning log is needed before deciding next steps.

## Inputs
- field boundaries and last season's records
- raw yield files
- calibration loads
- harvester width and speed records

## Steps
1. Collect and date-check raw yield files and calibration loads; list missing or stale items explicitly instead of assuming them.
2. Map the current state against yield by zone with data-quality flags, separating measured values from estimates and naming the source of each.
3. Build the cleaned yield map with cleaning log section by section, showing calculations, assumptions, and units so another person can reproduce it.
4. Stress-test the draft against building prescriptions on uncalibrated yield data; record what would change the conclusion, and by how much.
5. Review the cleaned yield map with cleaning log with the decision owner, resolve conflicts between sources, and assign every open item an owner and date.
6. Issue the final cleaned yield map with cleaning log summary-first, with supporting detail after it and a dated trigger for the next review.

## Outputs
Cleaned yield map with cleaning log with assumptions, data sources, calculations or checks shown, open items with owners and dates, and a summary of decisions and next actions. Key measure: yield by zone with data-quality flags.

## Limits and pitfalls
Decision support only. Pesticide, fertilizer, veterinary, and irrigation-water decisions must follow product labels, local regulation, and qualified agronomy/veterinary advice for the specific field or herd. Specific pitfall: building prescriptions on uncalibrated yield data.
