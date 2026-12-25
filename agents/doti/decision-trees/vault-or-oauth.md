# Decision tree: Vault or OAuth (Doti)

[All Doti decision trees](README.md) | [Doti overview](../README.md) | [Repository home](../../../README.md)

> Unofficial community reference, checked 2026-12-25.

## Use
Choosing how Doti signs in somewhere.

## Walk the tree
1. **Is an OAuth connection offered?**
   - Yes: prefer it; revocable and password-free.
   - No: continue.
2. **Is access recurring and truly delegated?**
   - No: sign in yourself each time.
   - Yes: Vault may fit.
3. **Is the credential unique to this site?**
   - No: rotate it before storing.
   - Yes: store with a review date.

## Rule of thumb
Every stored credential is standing authorization.
