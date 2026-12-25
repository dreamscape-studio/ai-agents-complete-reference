# Troubleshooting: work landed on the wrong machine

[Simular Sai overview](../README.md) | [troubleshooting index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Symptom
Accounts/files mixed across trust zones.

## Diagnose in order
1. Pause affected routines.
2. Inventory what sessions/data touched which machine.
3. Move routines to correct named machines.
4. Rotate credentials if exposure is plausible.
5. Add machine check to brief template.

## Fix and prevent
Correct the brief, Skill or machine assignment that allowed the failure; rerun watched in VM View before restoring any schedule. Record the incident in the routine charter: date, machine, artifact, credits spent, and the change made. If the cause sits in plan limits or undocumented behaviour, mark it NOT VERIFIED and ask Simular support rather than inventing a workaround that bypasses approvals.
