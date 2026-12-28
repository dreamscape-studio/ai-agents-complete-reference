# GPT4All — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-28. Not affiliated with GPT4All or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Where it lives

Free MIT-licensed desktop app, Python SDK and local inference ecosystem for running open-weight LLMs on consumer hardware. Official links are in [sources.md](sources.md).

## Documented surface

- Offline desktop chat with downloaded GGUF models on Windows, Windows ARM, macOS and Ubuntu
- Built-in model browser for discovering and downloading supported open-weight models
- LocalDocs retrieval-augmented generation over local .txt, .pdf, .md and .rst collections
- On-device Nomic embedding models for LocalDocs indexing and semantic retrieval
- Source references shown for LocalDocs answers in chat
- OpenAI-compatible local API server, off by default, on localhost port 4891
- Python SDK installable with pip install gpt4all, with chat sessions and text generation
- CPU inference without a required GPU, with Auto, CPU, GPU and Apple Metal device options where supported
- Adjustable model and application settings including context, temperature, threads and download path
- Optional remote-provider and Nomic Embed API settings in later builds, separate from fully local use

## Integration discipline

- Connect the least-privilege account first; widen only after a week of clean runs.
- Anything not listed above is NOT VERIFIED for GPT4All; confirm on official pages before relying on it.
- Keep an export of your data outside GPT4All so leaving stays possible.
