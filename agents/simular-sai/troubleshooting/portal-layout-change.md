# Troubleshooting: portal layout changed

[Simular Sai overview](../README.md) | [troubleshooting index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Symptom
A supplier/admin portal redesign breaks a routine.

## Diagnose in order
1. Watch a run in VM View to see new screens.
2. Update Skill steps.
3. Validate one item end to end.
4. Keep discrepancy stops during transition.

## Fix and prevent
Correct the brief, Skill or machine assignment that allowed the failure; rerun watched in VM View before restoring any schedule. Record the incident in the routine charter: date, machine, artifact, credits spent, and the change made. If the cause sits in plan limits or undocumented behaviour, mark it NOT VERIFIED and ask Simular support rather than inventing a workaround that bypasses approvals.
