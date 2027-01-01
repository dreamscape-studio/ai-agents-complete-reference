# LocalAI — Code review request (coding-and-development)

[LocalAI overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for LocalAI

LocalAI is self-hosted open-source AI engine and personal/team assistant with saved agents, chats, files and multimodal models on your own hardware behind OpenAI/Anthropic-compatible APIs. This coding-and-development guide is written for that shape and ties directly to your docker deployment work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current docker deployment setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Keep the diff small and single-purpose; split unrelated changes out.
2. Explain why the change exists, not only what it does.
3. Point reviewers to the riskiest lines and the tests that cover them.
4. Never merge generated or unread code; a human reads every line first.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: more an engine and platform than a turnkey consumer assistant: setup and model choice are on you.

## Evidence of done

- The code review request artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- More an engine and platform than a turnkey consumer assistant: setup and model choice are on you
- Model licences vary and some bar commercial use; the MIT code licence does not cover weights
- Windows desktop is experimental, and team roles/quotas were in development builds per the README
- Vendor claims are documented claims, not independent tests.
