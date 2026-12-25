# Troubleshooting: stuck at login or MFA

[Simular Sai overview](../README.md) | [troubleshooting index](README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25. Original guidance for using Sai (Simular); not affiliated with Simular. Vendor claims are labelled vendor-reported; unconfirmed items are marked NOT VERIFIED.

## Symptom
A run blocks on sign-in, MFA or session expiry.

## Diagnose in order
1. Check Sai Needs You for the exact blocker.
2. Sign in only through approval flow.
3. Never paste passwords/codes into prompts.
4. Consider dedicated least-privilege account.
5. Note session lifetime in charter.

## Fix and prevent
Correct the brief, Skill or machine assignment that allowed the failure; rerun watched in VM View before restoring any schedule. Record the incident in the routine charter: date, machine, artifact, credits spent, and the change made. If the cause sits in plan limits or undocumented behaviour, mark it NOT VERIFIED and ask Simular support rather than inventing a workaround that bypasses approvals.
