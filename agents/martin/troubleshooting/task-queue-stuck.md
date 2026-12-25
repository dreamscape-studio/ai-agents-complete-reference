# Tasks Queue Too Long — Martin troubleshooting

[Martin overview](../README.md) | [All Martin troubleshooting](README.md)

> Unofficial community reference, checked 2026-12-25. Original material under the repository MIT licence. Martin capabilities below are documented claims, not independently verified performance; anything unconfirmed is marked NOT VERIFIED. Confirm current features, plan entitlements and prices in official Martin sources before relying on them.

## Symptom
Basic two-task limit binds.

## Fix sequence
1. Order queue by deadline
2. keep one slot for urgent work
3. batch small captures
4. log waits as plan evidence
5. finish or cancel stale tasks

## If it persists
- Narrow Martin's scope for this task type and return to approval on every action.
- Record the failure in your weekly review with dates; patterns, not single incidents, should drive plan or exit decisions.
- Check official Martin documentation and support channels for current feature status; this reference marks unconfirmed items NOT VERIFIED rather than guessing.
