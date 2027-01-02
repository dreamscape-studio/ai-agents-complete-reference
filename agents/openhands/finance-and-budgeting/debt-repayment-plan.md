# OpenHands — Debt repayment plan (finance-and-budgeting)

[OpenHands overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for OpenHands

OpenHands is open-source platform for AI coding agents: run an autonomous software-development agent in a sandboxed workspace locally, self-hosted, or in OpenHands Cloud, with your own model keys. This finance-and-budgeting guide is written for that shape and ties directly to your mid task model switching work: use the documented surface, not a demo. Checked 2027-01-02; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current mid task model switching setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. List every debt with balance, interest rate and minimum payment.
2. Pay minimums on all, then direct extra money by a stated rule.
3. Compute the payoff date and total interest for each option.
4. For serious debt, seek a licensed debt adviser; this plan is arithmetic, not advice.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: approval caution: the agent runs code and shell commands in its sandbox — review diffs and test results before merging, and never give it production credentials.

## Evidence of done

- The debt repayment plan artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Approval caution: the agent runs code and shell commands in its sandbox — review diffs and test results before merging, and never give it production credentials
- Free software, paid inference: model calls are billed to your own provider keys, and long autonomous runs can consume large token budgets
- Self-hosting means you own updates, backups, sandbox isolation and key storage; the open tier has no managed safety net
- Vendor claims are documented claims, not independent tests.
