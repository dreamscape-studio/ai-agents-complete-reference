# Troubleshooting: BYOD run interrupted by sleep

[Simular Sai overview](../README.md) | [troubleshooting index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Symptom
Own-device runs stop mid-task.

## Diagnose in order
1. Check agent running and machine awake.
2. Align schedules with awake windows.
3. Move unattended work to cloud.
4. Resume from History state, verify partial artifacts.

## Fix and prevent
Correct the brief, Skill or machine assignment that allowed the failure; rerun watched in VM View before restoring any schedule. Record the incident in the routine charter: date, machine, artifact, credits spent, and the change made. If the cause sits in plan limits or undocumented behaviour, mark it NOT VERIFIED and ask Simular support rather than inventing a workaround that bypasses approvals.
