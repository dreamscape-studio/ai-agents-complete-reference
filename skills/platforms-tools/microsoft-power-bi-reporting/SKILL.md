---
name: microsoft-power-bi-reporting
description: "Use when: a report or dashboard in Microsoft Power BI Reporting is needed, built on semantic models, DAX measures, row-level security, and workspaces."
license: MIT
---

# Microsoft Power BI Reporting

Category: platforms-tools

## When to use

A report or dashboard in Microsoft Power BI Reporting is needed, built on semantic models, DAX measures, row-level security, and workspaces.

## Inputs

Business questions, data sources, metric definitions, audience, and refresh schedule.

## Steps

1. Agree metric definitions in writing before building; the same name must mean the same calculation everywhere.
2. Connect and model the data in Microsoft Power BI Reporting using semantic models, DAX measures, row-level security, and workspaces, keeping transformations in the model rather than per-chart.
3. Build the dashboard top-down: headline numbers first, then breakdowns, then detail tables.
4. Add filters and drill paths the audience actually uses, and remove charts nobody can explain.
5. Validate every number against a known source or hand calculation for one period.
6. Set refresh schedules, access permissions, and a note explaining definitions and caveats on the dashboard itself.

## Outputs

A validated dashboard with documented metric definitions, sensible filters, and controlled access.

## Limits and pitfalls

Pretty charts with wrong joins mislead faster than tables: check row counts after every join and beware duplicated measures from many-to-many relationships.
