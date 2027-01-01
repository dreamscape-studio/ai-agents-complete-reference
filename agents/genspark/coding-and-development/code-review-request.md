# Genspark — Code review request (coding-and-development)

[Genspark overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Genspark

Genspark is general-purpose AI workspace / multi-agent productivity platform. This coding-and-development guide is written for that shape and ties directly to your contract clause summariser work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current contract clause summariser setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Keep the diff small and single-purpose; split unrelated changes out.
2. Explain why the change exists, not only what it does.
3. Point reviewers to the riskiest lines and the tests that cover them.
4. Never merge generated or unread code; a human reads every line first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: credit system is complex: task costs vary, flagship models/media use credits, Free Quota is capped weekly, fair-use limits apply.

## Evidence of done

- The code review request artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Credit system is complex: task costs vary, flagship models/media use credits, Free Quota is capped weekly, fair-use limits apply
- Free plan is effectively a capped trial: daily credits end permanently once the lifetime allowance is used
- Plan benefits, model lineups and prices change; in-product pricing is authoritative
- Vendor claims are documented claims, not independent tests.
