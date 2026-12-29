# Khoj — Multilingual documents prompt

[Khoj overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## When to use this

Use this when you want to index and query documents in several languages with Khoj. It is written for
Khoj's actual shape — self-hosted open-source personal ai second brain over your documents and the web, with custom agents and scheduled automations — not as a generic chatbot
exercise. Checked 2026-12-26; unconfirmed product claims are marked NOT VERIFIED.

## Inputs to prepare

- The goal in one sentence, plus what "done" looks like
- The facts only you know: dates, names, constraints, budget or time limit
- Any source material the answer must stay faithful to
- What must never happen without your explicit approval

## Steps

1. Copy the prompt and fill every bracket.
2. Send it; if the answer is vague, ask for the missing specifics by name.
3. Check names, dates and numbers against your own records.
4. Ask for a shorter final version once the content is right.

## Approval gate

Anything that spends money, sends a message in your name, changes an
account or booking, or shares private data waits for your explicit yes.
For Khoj specifically: maintenance mode: only bug fixes and targeted high-value features; successor project is pipali.

## Evidence of done

- The output itself, saved or linked, not a promise that it exists
- Names, dates and numbers checked against your own records
- Open questions listed instead of silently guessed

## Limits

- Khoj Cloud is shut down; self-hosting means you run, secure, back up and upgrade the server
- AGPL-3.0 copyleft: network-facing modified deployments must offer source; unsuitable for closed embedding without advice
- Vendor capability claims are documented claims, not independent tests;
  verify on low-stakes work first. NOT VERIFIED where marked.

## Copy-ready prompt

```text
Help me with multilingual documents.
Goal: [one sentence]
Facts only I know: [dates, names, constraints, budget or time limit]
Source material to stay faithful to: [paste or link]
Must wait for my explicit approval: spending, sending, deleting, sharing.
Return: the output itself, open questions named instead of guessed,
and the evidence that proves it is done.
```
