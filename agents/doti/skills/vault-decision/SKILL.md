---
name: doti-vault-decision
description: Vault Decision with Doti, the texting AI assistant. Use when: You are deciding whether to store a login or card in the Vault.
---

# Vault Decision (Doti)

[All Doti skills](../README.md) | [Doti overview](../../README.md) | [Repository home](../../../../README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Doti or Wordbricks, Inc.

## When to use
You are deciding whether to store a login or card in the Vault.

## Steps
1. Ask what the task needs: one-time sign-in or recurring access.
2. Prefer OAuth connections over stored passwords where offered.
3. Store only credentials for sites you truly delegate; review the list monthly.
4. Remember the documented design: usable by Doti, not readable, outside model context.

## Guardrail
Convenience compounds risk. Every stored credential is a standing authorization.

## Evidence
Keep the task text, Doti's completion report, and your verification of the actual
artifact (sent item, booking, source page). A report alone is not proof.
