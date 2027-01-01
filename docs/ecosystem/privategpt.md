# PrivateGPT private document Q&A (Zylon) — ecosystem reference

Checked 2027-01-01 against the pinned release v1.0.1 (commit
88d7e259a455625796e3d5cd829c7de78f076231, 2026-06-18).
Licence/source verification: Apache-2.0, full LICENSE text re-read
at the pin 2027-01-01; no NOTICE file at the pin, so no extra
attribution notice must be carried. Stars: 57,706 (measured
2027-01-01). Original summary; no upstream code copied. Product
names belong to their owners; no affiliation or endorsement is
implied.

## What it is

An open-source API layer for asking questions over your own documents
with retrieval-augmented generation (retrieval with citations, document
ingestion), designed to run privately so documents need not leave your
infrastructure. It does not run models itself: it connects to an
OpenAI-compatible inference server (for example Ollama, llama.cpp or
vLLM), which is where local models are served. At the checked pin the
project also claims broader agent-facing scope — skills, custom tools,
MCP connectors and text-to-SQL — beyond document Q&A; those wider
claims are pin-README claims, not deployment-verified here, and this
page's focus remains the private document-Q&A / RAG layer.

- Category: Private RAG / knowledge
- Source: https://github.com/zylon-ai/private-gpt
- Licence: Apache-2.0 (open API layer only; the Zylon enterprise
  platform — RBAC, SIEM, air-gapped Kubernetes — is a separate
  commercial product)

## Why it matters for agent builders

- Reference architecture for private, self-hosted document Q&A behind
  an API an agent can call.
- A comparison point against other local RAG layers for
  knowledge-grounded assistants.
- Apache-2.0 terms suit adaptation with attribution; retain licence
  and attribution notices per Apache-2.0 §4 if material is adapted.

## Limits and honest caveats

Answer quality depends heavily on the local model, embedding choice
and document preparation; feature claims above are verified at pin
level against README at the pin (RAG with citations, document
ingestion, connects to OpenAI-compatible local inference); NOT
verified against a running deployment.
Enterprise features named above are not in the open pin.

## Attribution

Facts above summarise the official source at
https://github.com/zylon-ai/private-gpt (Apache-2.0).
This page is original text under this repository's MIT licence.
