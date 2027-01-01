# LocalAI — Dependency upgrade check (coding-and-development)

[LocalAI overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for LocalAI

LocalAI is self-hosted open-source AI engine and personal/team assistant with saved agents, chats, files and multimodal models on your own hardware behind OpenAI/Anthropic-compatible APIs. This coding-and-development guide is written for that shape and ties directly to your hardware sizing for local models work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current hardware sizing for local models setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Read the changelog for breaking changes before upgrading.
2. Check the licence of the new version and any new transitive packages.
3. Upgrade one dependency at a time and run the full test suite.
4. Pin exact versions and record why the upgrade was accepted.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: more an engine and platform than a turnkey consumer assistant: setup and model choice are on you.

## Evidence of done

- The dependency upgrade check artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- More an engine and platform than a turnkey consumer assistant: setup and model choice are on you
- Model licences vary and some bar commercial use; the MIT code licence does not cover weights
- Windows desktop is experimental, and team roles/quotas were in development builds per the README
- Vendor claims are documented claims, not independent tests.
