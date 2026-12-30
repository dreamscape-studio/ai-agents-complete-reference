# SillyTavern — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-30. Not affiliated with SillyTavern or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Documented capabilities

| Documented capability | Workflow pattern |
|---|---|
| Unified interface for many LLM backends: KoboldAI/CPP, Horde, NovelAI, text-generation-webui, Tabby, OpenAI, OpenRouter, Claude, Mistral and more | State the goal, the deadline, the approval limit, and what evidence proves it is done |
| Character cards and personas with multi-character group chats and a Visual Novel Mode | Name the inputs only you know and remove secrets before starting |
| WorldInfo lorebooks that inject setting facts only when keywords trigger them | Run a small first pass and read the result critically before widening scope |
| Deep prompt control: presets, regex scripts, quick replies and auto-translate | Set the approval gate: spending, sending and deleting wait for your yes |
| Image generation through Automatic1111/ComfyUI APIs inside the chat | Save the output where you will find it again, dated, with measured numbers |
| Text-to-speech voice models for spoken character replies | Test the failure path once: wrong input, missing access, stale data |
| Third-party extensions ecosystem for extra features | Check names, dates and prices against primary sources |
| Local web app (Node.js 20+) with mobile-friendly layout, Docker and Android via Termux | Log corrections so the same mistake is not repeated |
| Chats, characters and settings stored locally; no hosted service and no programmatic tracking | Decide the review date and owner before relying on it daily |
| Free with a local backend, or pay only your cloud API bill | Confirm export or exit path before deep dependence |

## How to delegate well

1. **Goal in one sentence.** Name the outcome, not the steps.
2. **Constraints.** Date window, budget ceiling, what must never happen without your yes.
3. **Evidence.** Say what proof closes the task: a file, a log, a confirmation.
4. **Review.** Check names, dates and numbers against your own records.

## Honest limits

- Frontend only: it ships no model, so you must connect a backend or API key before anything answers
- Steep learning curve by design; not a ready-to-chat general assistant
- No built-in multi-user account system like Open WebUI; a personal power tool
- AGPL-3.0 copyleft applies to redistribution or hosted modifications of SillyTavern itself
- Imported presets, character cards and extensions can carry scripts: install only from trusted sources
