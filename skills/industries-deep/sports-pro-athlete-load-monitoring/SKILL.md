---
name: sports-pro-athlete-load-monitoring
description: Monitor athlete training load with session data, wellness flags, and escalation to medical staff.
license: MIT
---

# Sports Pro Athlete Load Monitoring

Category: industries-deep / professional-sports

## When to use
Use when the task is to monitor athlete training load with session data, wellness flags, and escalation to medical staff and a structured, evidence-based load monitoring dashboard and flag log is needed before deciding next steps.

## Inputs
- fixture calendar and squad or venue constraints
- session duration and intensity ratings
- wellness questionnaire responses
- match minutes

## Steps
1. Collect and date-check session duration and intensity ratings and wellness questionnaire responses; list missing or stale items explicitly instead of assuming them.
2. Map the current state against acute-to-chronic load ratio and flagged athletes reviewed, separating measured values from estimates and naming the source of each.
3. Build the load monitoring dashboard and flag log section by section, showing calculations, assumptions, and units so another person can reproduce it.
4. Stress-test the draft against coaching decisions made from load numbers without medical input; record what would change the conclusion, and by how much.
5. Review the load monitoring dashboard and flag log with the decision owner, resolve conflicts between sources, and assign every open item an owner and date.
6. Issue the final load monitoring dashboard and flag log summary-first, with supporting detail after it and a dated trigger for the next review.

## Outputs
Load monitoring dashboard and flag log with assumptions, data sources, calculations or checks shown, open items with owners and dates, and a summary of decisions and next actions. Key measure: acute-to-chronic load ratio and flagged athletes reviewed.

## Limits and pitfalls
Performance-operations and administration support only. Medical clearance, return-to-play, anti-doping, safeguarding, and contract decisions belong to qualified medical, legal, and governing-body processes. Specific pitfall: coaching decisions made from load numbers without medical input.
