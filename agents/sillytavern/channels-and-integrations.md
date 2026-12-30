# SillyTavern — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-30. Not affiliated with SillyTavern or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Where it lives

Locally installed LLM frontend for power users: character and persona chat, lorebooks, group chats and deep prompt control over any local or cloud model. Official links are in [sources.md](sources.md).

## Documented surface

- Unified interface for many LLM backends: KoboldAI/CPP, Horde, NovelAI, text-generation-webui, Tabby, OpenAI, OpenRouter, Claude, Mistral and more
- Character cards and personas with multi-character group chats and a Visual Novel Mode
- WorldInfo lorebooks that inject setting facts only when keywords trigger them
- Deep prompt control: presets, regex scripts, quick replies and auto-translate
- Image generation through Automatic1111/ComfyUI APIs inside the chat
- Text-to-speech voice models for spoken character replies
- Third-party extensions ecosystem for extra features
- Local web app (Node.js 20+) with mobile-friendly layout, Docker and Android via Termux
- Chats, characters and settings stored locally; no hosted service and no programmatic tracking
- Free with a local backend, or pay only your cloud API bill

## Integration discipline

- Connect the least-privilege account first; widen only after a week of clean runs.
- Anything not listed above is NOT VERIFIED for SillyTavern; confirm on official pages before relying on it.
- Keep an export of your data outside SillyTavern so leaving stays possible.
