# Ollama — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-29. Not affiliated with Ollama or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Where it lives

Local-first model runtime and assistant backend for running open models on your own machine, with CLI, local API and optional cloud models. Official links are in [sources.md](sources.md).

## Documented surface

- Local model runtime and chat on macOS, Windows and Linux, plus a Docker image, for open-weight models pulled from the Ollama library
- Command-line workflow to pull, run, list, show, copy, create and remove models, including customised models built from a Modelfile
- Local REST API on localhost port 11434 for chat, generation, embeddings and model management
- OpenAI-compatible API subset and Anthropic Messages API subset so existing clients and coding agents can point at local or cloud models
- Tool calling (function calling), including parallel and multi-turn agent loops, with compatible models
- Structured outputs enforcing a JSON schema on local model responses (cloud models currently do not support structured outputs, per official docs)
- Vision input with compatible multimodal models, accepting images alongside text in CLI, API and SDKs
- Text embeddings via the embed API for semantic search, retrieval and RAG pipelines built by the user
- Thinking controls with compatible reasoning models, and streaming responses in CLI, API and SDKs
- Official Python and JavaScript libraries for building personal assistants and automations on local or cloud models

## Integration discipline

- Connect the least-privilege account first; widen only after a week of clean runs.
- Anything not listed above is NOT VERIFIED for Ollama; confirm on official pages before relying on it.
- Keep an export of your data outside Ollama so leaving stays possible.
