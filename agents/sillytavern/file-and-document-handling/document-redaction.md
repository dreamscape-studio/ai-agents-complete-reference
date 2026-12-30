# SillyTavern — Document redaction (file-and-document-handling)

[SillyTavern overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for SillyTavern

SillyTavern is locally installed LLM frontend for power users: character and persona chat, lorebooks, group chats and deep prompt control over any local or cloud model. This file-and-document-handling guide is written for that shape and ties directly to your local backend connection work: use the documented surface, not a demo. Checked 2026-12-30; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current local backend connection setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Redact the underlying text, not just the visual layer.
2. Check metadata, comments and tracked changes too.
3. Verify by searching the redacted file for removed terms.
4. Share the redacted copy only; keep originals private.
5. Apply this with SillyTavern to your local backend connection work first, on a low-stakes example, and keep the evidence before widening scope.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: frontend only: it ships no model, so you must connect a backend or API key before anything answers.

## Evidence of done

- The document redaction artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Frontend only: it ships no model, so you must connect a backend or API key before anything answers
- Steep learning curve by design; not a ready-to-chat general assistant
- No built-in multi-user account system like Open WebUI; a personal power tool
- Vendor claims are documented claims, not independent tests.
