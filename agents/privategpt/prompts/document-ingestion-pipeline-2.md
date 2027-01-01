# PrivateGPT — Document ingestion pipeline (advanced variant) (prompt)

[PrivateGPT overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for PrivateGPT

PrivateGPT is open-source private AI API layer for local models: document ingestion, retrieval with citations (RAG), tools, MCP connectors and database/CSV access behind a Claude-style messages API — a developer backend, not a general-purpose assistant. This prompt guide is written for that shape and ties directly to your document ingestion pipeline — advanced variant work: use the documented surface, not a demo. Checked 2027-01-01; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current document ingestion pipeline — advanced variant setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Revisit document ingestion pipeline after the basic pass works: name what still fails or costs too much.
2. Add the hard cases: missing inputs, conflicting sources, tight deadlines.
3. Tighten the approval gate for the advanced variant and log every override.
4. Compare against the basic version on the same real example and keep the better one.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: approval caution: approve it only for its narrow scope — private document Q&A/RAG backends; it is not a general assistant, has no consumer app, and the workbench UI is a demonstrator, not the product.

## Evidence of done

- The output itself, saved or linked, dated, with numbers you measured
- Open questions listed instead of guessed
- A named owner for the next review date

## Limits

- Approval caution: approve it only for its narrow scope — private document Q&A/RAG backends; it is not a general assistant, has no consumer app, and the workbench UI is a demonstrator, not the product
- It runs no models itself: you must provision, size and maintain an inference server plus an embedding model, and answer quality is capped by the local models you can afford to run
- No OAuth or organisation management in the open layer (per the project's compatibility table); multi-user governance means building it yourself or buying Zylon
- Vendor claims are documented claims, not independent tests.

## Copy-ready prompt

```text
Help me with document ingestion pipeline.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```

## Hard cases for this variant

- **Missing input:** the key fact for document ingestion pipeline is absent — ask once, name exactly what is missing, do not guess it.
- **Conflicting sources:** two sources disagree — show both, rank by source priority, escalate the tie.
- **Tight deadline:** state what can be done safely in the time left and what must wait.
- **Approval pressure:** a committing step is requested without a clear yes — stop at the gate and log the override request.
