# GPT4All — capabilities

[All agents](../README.md) | [Repository home](../../README.md)

> Unofficial community reference, checked 2026-12-28. Not affiliated with GPT4All or its maker. Where this page and official sources conflict, the official source wins. Items marked NOT VERIFIED could not be confirmed from official/public sources on the check date.

## Documented capabilities

| Capability | Verify |
|---|---|
| Offline desktop chat with downloaded GGUF models on Windows, Windows ARM, macOS and Ubuntu | Verify with one low-stakes real task and compare against your own records |
| Built-in model browser for discovering and downloading supported open-weight models | Check the approval gate before anything sends, spends or deletes |
| LocalDocs retrieval-augmented generation over local .txt, .pdf, .md and .rst collections | Test export and deletion before depending on this |
| On-device Nomic embedding models for LocalDocs indexing and semantic retrieval | Confirm current limits on the official page; pricing and caps change quietly |
| Source references shown for LocalDocs answers in chat | Keep secrets and other people's private data out of the first test |
| OpenAI-compatible local API server, off by default, on localhost port 4891 | Measure time and corrections, not just whether it answered |
| Python SDK installable with pip install gpt4all, with chat sessions and text generation | Re-check after updates; documented behaviour can drift |
| CPU inference without a required GPU, with Auto, CPU, GPU and Apple Metal device options where supported | Name the evidence that proves it worked before you start |
| Adjustable model and application settings including context, temperature, threads and download path | Try the failure case once: missing input, wrong name, tight deadline |
| Optional remote-provider and Nomic Embed API settings in later builds, separate from fully local use | Save the output where you will find it again, dated |

## How to delegate well

1. **Goal in one sentence.** Name the outcome, not the steps.
2. **Constraints.** Date window, budget ceiling, what must never happen without your yes.
3. **Evidence.** Say what proof closes the task: a file, a log, a confirmation.
4. **Review.** Check names, dates and numbers against your own records.

## Honest limits

- Maintenance appears frozen: latest release v3.10.0 was in February 2025 and the main branch last pushed 2025-05-27; a reported non-maintained maintenance mode statement is NOT VERIFIED from a primary Nomic notice on the official download page
- Newer GGUF architectures released after its bundled backend may fail to load, and the curated model catalog can lag current releases
- Quality and speed are bounded by local hardware; larger models need substantial RAM or VRAM and CPU-only generation can be slow
- LocalDocs is snippet retrieval, not whole-document understanding: defaults retrieve few short excerpts and answers can still hallucinate
- Linux build is x86-64 only with no ARM build, macOS requires Monterey 12.6 or newer, and individual model licences vary despite the app being MIT
