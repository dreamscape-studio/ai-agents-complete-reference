# Aider — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-28. Not affiliated with Aider or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Where it lives

Open-source terminal AI pair-programming tool that edits code in a local Git repository using a chosen LLM. Official links are in [sources.md](sources.md).

## Documented surface

- Edit files in a local Git repository through a terminal chat session
- Build a repository map that supplies codebase structure as model context
- Connect to many hosted LLM providers, including Anthropic, OpenAI, Gemini, DeepSeek, and OpenRouter
- Use local models through routes such as Ollama and LM Studio
- Automatically commit accepted changes to Git with generated commit messages
- Run configured linters and tests after edits and attempt fixes from their output
- Work across more than 100 programming and markup languages
- Use code, architect, ask, and help chat modes for different kinds of interaction
- Add images and web pages to a chat as visual or reference context
- Watch for AI comments in an editor, accept voice requests, and support scripted command-line or Python use

## Integration discipline

- Connect the least-privilege account first; widen only after a week of clean runs.
- Anything not listed above is NOT VERIFIED for Aider; confirm on official pages before relying on it.
- Keep an export of your data outside Aider so leaving stays possible.
