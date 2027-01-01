# SillyTavern — Dependency upgrade check (coding-and-development)

[SillyTavern overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for SillyTavern

SillyTavern is locally installed LLM frontend for power users: character and persona chat, lorebooks, group chats and deep prompt control over any local or cloud model. This coding-and-development guide is written for that shape and ties directly to your image generation in chat work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current image generation in chat setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Read the changelog for breaking changes before upgrading.
2. Check the licence of the new version and any new transitive packages.
3. Upgrade one dependency at a time and run the full test suite.
4. Pin exact versions and record why the upgrade was accepted.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: frontend only: it ships no model, so you must connect a backend or API key before anything answers.

## Evidence of done

- The dependency upgrade check artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Frontend only: it ships no model, so you must connect a backend or API key before anything answers
- Steep learning curve by design; not a ready-to-chat general assistant
- No built-in multi-user account system like Open WebUI; a personal power tool
- Vendor claims are documented claims, not independent tests.
