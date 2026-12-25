# Decision tree: Connector Scope

> Unofficial community reference, checked 2026-12-25. Original writing under the repository MIT licence. Genspark capabilities below are documented claims, not independent proof; unconfirmed items are marked NOT VERIFIED. In-product pricing and limits win over this page.

Decide how much account access a task really needs.

```text
Does the task only read?
|-- YES -> Yes: grant read-only scope and review output against the source app.
`-- NO  -> No, it writes or sends: add an approval gate, a register entry and a revocation path first.
```

## Worked reading

Start at the question, answer honestly rather than aspirationally, and follow exactly one branch. If both branches feel true, the task is really two tasks: split it, route each half separately, and keep separate credit ceilings.

## Guardrail

If you cannot explain why the connection exists, do not connect it. Where a branch touches pricing, the dated snapshot in [pricing and limits](../pricing-and-limits.md) is a starting point and in-product pricing wins; Team figures remain NOT VERIFIED.
