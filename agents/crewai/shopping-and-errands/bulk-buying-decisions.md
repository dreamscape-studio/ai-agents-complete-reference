# CrewAI — Bulk buying decisions (shopping-and-errands)

[CrewAI overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for CrewAI

CrewAI is open-source Python framework for multi-agent systems: role-based Crews of agents plus event-driven Flows, with the commercial CrewAI AMP platform for deployment and governance. This shopping-and-errands guide is written for that shape and ties directly to your docker deployment work: use the documented surface, not a demo. Checked 2027-01-02; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current docker deployment setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Compute unit price and realistic usage rate.
2. Check storage and expiry before quantity.
3. Split with others only with agreed shares.
4. Review after a month whether it saved money.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: approval caution: crews can call tools and APIs autonomously — gate anything that sends, pays or deletes behind human-in-the-loop approval.

## Evidence of done

- The bulk buying decisions artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Approval caution: crews can call tools and APIs autonomously — gate anything that sends, pays or deletes behind human-in-the-loop approval
- It is a developer framework: you write and maintain Python code; there is no consumer assistant app
- AMP pricing cliff: Basic stops at 50 executions/month and the next step is a custom Enterprise contract, with no published mid-tier
- Vendor claims are documented claims, not independent tests.
