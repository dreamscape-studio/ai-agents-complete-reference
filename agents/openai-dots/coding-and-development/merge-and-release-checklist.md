# OpenAI dots — Merge and release checklist (coding-and-development)

[OpenAI dots overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for OpenAI dots

OpenAI dots is hosted always-on personal agent inside ChatGPT, with its own cloud computer and browser. This coding-and-development guide is written for that shape and ties directly to your feedback to pull request skill work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current feedback to pull request skill setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Confirm review approval, green CI and no unresolved comments.
2. Check version bump, changelog entry and migration notes are present.
3. Verify no secrets, debug flags or licence-incompatible code slipped in.
4. Tag the release and keep a rollback path ready before announcing.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: dots can still make mistakes; OpenAI itself says to review consequential work.

## Evidence of done

- The merge and release checklist artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Dots can still make mistakes; OpenAI itself says to review consequential work
- Usage allowances for deeper work are not published as exact numbers; Plus has a temporarily raised daily limit that may go down
- Availability is rolling out gradually and varies by plan, age (18+ on Plus/Pro), region, workspace, and residency settings
- Vendor claims are documented claims, not independent tests.
