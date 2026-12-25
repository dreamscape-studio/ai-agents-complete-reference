---
name: caddy-freelance-invoice-chase
description: Freelance invoice chase with Caddy in iMessage, RCS or WhatsApp, with approval before sensitive actions.
---

# Freelance invoice chase

> Unofficial original material for using Caddy, checked 2026-12-25. Documented capabilities only; anything beyond official pages is marked NOT VERIFIED. See [../../sources.md](../../sources.md).

## Goal

Turn invoice unpaid past terms into a polite chase draft for approval, without opening another app or inbox.

## Inputs that matter

Invoice date, amount, client. Missing inputs are the usual cause of a confident wrong answer, so name the source explicitly.

## Approval points

Sending email, creating invites, changing data and placing orders are documented approval points. Keep them that way even after early successes.

## Risk note

Chasing an invoice already paid is the risk to design around: ask for the evidence (time, link, total, draft) in the same reply.

## Refinement loop

After the first run, tell Caddy what was noise and what was missing. Proactive help only stays welcome if its thresholds match your life.
