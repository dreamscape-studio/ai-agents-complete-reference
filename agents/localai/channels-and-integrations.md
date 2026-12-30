# LocalAI — channels and integrations

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-30. Not affiliated with LocalAI or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Where it lives

Self-hosted open-source AI engine and personal/team assistant with saved agents, chats, files and multimodal models on your own hardware behind OpenAI/Anthropic-compatible APIs. Official links are in [sources.md](sources.md).

## Documented surface

- Saved agents with tools, skills, files, Knowledge collections, Projects and triggers in the web UI
- 80+ backends: text, vision, speech-to-text, text-to-speech and realtime speech, image, video, music, embeddings, reranking and object detection
- OpenAI- and Anthropic-compatible API formats, so existing clients and agents can point at your own server
- MCP client and server support for tool integration in both directions
- Add-ons library: office documents, sandbox, tables, chat apps, mail and calendar
- Terminal agent that asks approval before state-changing actions
- Models from the built-in gallery, Hugging Face, the Ollama OCI registry and other OCI registries
- Runs on CPU or GPU across NVIDIA, AMD, Intel, Apple Silicon, Vulkan and Jetson hardware
- Docker, Docker Compose, Kubernetes/Helm, Podman and desktop app (macOS/Linux; Windows experimental)
- API-key authentication with roles and quotas, plus a distributed/P2P mode

## Integration discipline

- Connect the least-privilege account first; widen only after a week of clean runs.
- Anything not listed above is NOT VERIFIED for LocalAI; confirm on official pages before relying on it.
- Keep an export of your data outside LocalAI so leaving stays possible.
