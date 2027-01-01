# SillyTavern — Subscription audit (finance-and-budgeting)

[SillyTavern overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for SillyTavern

SillyTavern is locally installed LLM frontend for power users: character and persona chat, lorebooks, group chats and deep prompt control over any local or cloud model. This finance-and-budgeting guide is written for that shape and ties directly to your docker deployment work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current docker deployment setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. List every recurring charge with amount, renewal date and owner.
2. Mark each keep, downgrade or cancel based on actual use.
3. Cancel through the provider and keep the confirmation.
4. Re-audit quarterly; subscriptions creep back silently.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: frontend only: it ships no model, so you must connect a backend or API key before anything answers.

## Evidence of done

- The subscription audit artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Frontend only: it ships no model, so you must connect a backend or API key before anything answers
- Steep learning curve by design; not a ready-to-chat general assistant
- No built-in multi-user account system like Open WebUI; a personal power tool
- Vendor claims are documented claims, not independent tests.
