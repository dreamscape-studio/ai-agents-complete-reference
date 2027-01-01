# LocalAI — Feature implementation plan (coding-and-development)

[LocalAI overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for LocalAI

LocalAI is self-hosted open-source AI engine and personal/team assistant with saved agents, chats, files and multimodal models on your own hardware behind OpenAI/Anthropic-compatible APIs. This coding-and-development guide is written for that shape and ties directly to your distributed and p2p mode work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current distributed and p2p mode setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Write the user-visible outcome and what is explicitly out of scope.
2. List files to touch, data changes and migration or rollback needs.
3. Split the work into reviewable slices, each testable on its own.
4. Name risks and unknowns, and prototype the riskiest slice first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: more an engine and platform than a turnkey consumer assistant: setup and model choice are on you.

## Evidence of done

- The feature implementation plan artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- More an engine and platform than a turnkey consumer assistant: setup and model choice are on you
- Model licences vary and some bar commercial use; the MIT code licence does not cover weights
- Windows desktop is experimental, and team roles/quotas were in development builds per the README
- Vendor claims are documented claims, not independent tests.
