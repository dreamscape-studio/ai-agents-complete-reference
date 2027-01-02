# CrewAI — Debt repayment plan (finance-and-budgeting)

[CrewAI overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for CrewAI

CrewAI is open-source Python framework for multi-agent systems: role-based Crews of agents plus event-driven Flows, with the commercial CrewAI AMP platform for deployment and governance. This finance-and-budgeting guide is written for that shape and ties directly to your mid flow model switching work: use the documented surface, not a demo. Checked 2027-01-02; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current mid flow model switching setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. List every debt with balance, interest rate and minimum payment.
2. Pay minimums on all, then direct extra money by a stated rule.
3. Compute the payoff date and total interest for each option.
4. For serious debt, seek a licensed debt adviser; this plan is arithmetic, not advice.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: approval caution: crews can call tools and APIs autonomously — gate anything that sends, pays or deletes behind human-in-the-loop approval.

## Evidence of done

- The debt repayment plan artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Approval caution: crews can call tools and APIs autonomously — gate anything that sends, pays or deletes behind human-in-the-loop approval
- It is a developer framework: you write and maintain Python code; there is no consumer assistant app
- AMP pricing cliff: Basic stops at 50 executions/month and the next step is a custom Enterprise contract, with no published mid-tier
- Vendor claims are documented claims, not independent tests.
