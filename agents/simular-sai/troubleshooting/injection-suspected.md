# Troubleshooting: suspected prompt injection

[Simular Sai overview](../README.md) | [troubleshooting index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Symptom
Source content tried to redirect Sai's destination or amounts.

## Diagnose in order
1. Stop the task.
2. Preserve artifact/history evidence.
3. Verify destination/recipient out of band.
4. Tighten brief data-not-orders rule.
5. Report the source.

## Fix and prevent
Correct the brief, Skill or machine assignment that allowed the failure; rerun watched in VM View before restoring any schedule. Record the incident in the routine charter: date, machine, artifact, credits spent, and the change made. If the cause sits in plan limits or undocumented behaviour, mark it NOT VERIFIED and ask Simular support rather than inventing a workaround that bypasses approvals.
