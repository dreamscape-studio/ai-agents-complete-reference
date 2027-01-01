# Genspark — Feature implementation plan (coding-and-development)

[Genspark overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Genspark

Genspark is general-purpose AI workspace / multi-agent productivity platform. This coding-and-development guide is written for that shape and ties directly to your competitor scan analyst work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current competitor scan analyst setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write the user-visible outcome and what is explicitly out of scope.
2. List files to touch, data changes and migration or rollback needs.
3. Split the work into reviewable slices, each testable on its own.
4. Name risks and unknowns, and prototype the riskiest slice first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: credit system is complex: task costs vary, flagship models/media use credits, Free Quota is capped weekly, fair-use limits apply.

## Evidence of done

- The feature implementation plan artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Credit system is complex: task costs vary, flagship models/media use credits, Free Quota is capped weekly, fair-use limits apply
- Free plan is effectively a capped trial: daily credits end permanently once the lifetime allowance is used
- Plan benefits, model lineups and prices change; in-product pricing is authoritative
- Vendor claims are documented claims, not independent tests.
