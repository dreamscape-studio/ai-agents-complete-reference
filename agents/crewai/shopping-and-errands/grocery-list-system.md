# CrewAI — Grocery list system (shopping-and-errands)

[CrewAI overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for CrewAI

CrewAI is open-source Python framework for multi-agent systems: role-based Crews of agents plus event-driven Flows, with the commercial CrewAI AMP platform for deployment and governance. This shopping-and-errands guide is written for that shape and ties directly to your docker deployment work: use the documented surface, not a demo. Checked 2027-01-02; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current docker deployment setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Build the list from the meal plan.
2. Group by store section to cut time.
3. Mark substitutes you accept in advance.
4. Review the receipt against the list once.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: approval caution: crews can call tools and APIs autonomously — gate anything that sends, pays or deletes behind human-in-the-loop approval.

## Evidence of done

- The grocery list system artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Approval caution: crews can call tools and APIs autonomously — gate anything that sends, pays or deletes behind human-in-the-loop approval
- It is a developer framework: you write and maintain Python code; there is no consumer assistant app
- AMP pricing cliff: Basic stops at 50 executions/month and the next step is a custom Enterprise contract, with no published mid-tier
- Vendor claims are documented claims, not independent tests.
