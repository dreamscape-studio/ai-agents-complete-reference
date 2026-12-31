# SillyTavern — Alert monitoring (search-and-retrieval)

[SillyTavern overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for SillyTavern

SillyTavern is locally installed LLM frontend for power users: character and persona chat, lorebooks, group chats and deep prompt control over any local or cloud model. This search-and-retrieval guide is written for that shape and ties directly to your extension vetting work: use the documented surface, not a demo. Checked 2026-12-31; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current extension vetting setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Set alerts only where action follows within a day.
2. Tune keywords until false positives are rare.
3. Route alerts to one digest, not many pings.
4. Audit alert value quarterly.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: frontend only: it ships no model, so you must connect a backend or API key before anything answers.

## Evidence of done

- The alert monitoring artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Frontend only: it ships no model, so you must connect a backend or API key before anything answers
- Steep learning curve by design; not a ready-to-chat general assistant
- No built-in multi-user account system like Open WebUI; a personal power tool
- Vendor claims are documented claims, not independent tests.
