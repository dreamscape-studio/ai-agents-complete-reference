# Folk — Feature implementation plan (coding-and-development)

[Folk overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Folk

Folk is hosted messaging-native personal agent with characters, memory, skills, and a private cloud computer / sandbox per account (some accounts, per privacy policy). This coding-and-development guide is written for that shape and ties directly to your code fix request work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current code fix request setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write the user-visible outcome and what is explicitly out of scope.
2. List files to touch, data changes and migration or rollback needs.
3. Split the work into reviewable slices, each testable on its own.
4. Name risks and unknowns, and prototype the riskiest slice first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: character/chat-first surface: task execution depth beyond chat is NOT VERIFIED.

## Evidence of done

- The feature implementation plan artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Character/chat-first surface: task execution depth beyond chat is NOT VERIFIED
- Daily usage limits apply and may differ by region
- Anything not documented on official pages is NOT VERIFIED
- Vendor claims are documented claims, not independent tests.
