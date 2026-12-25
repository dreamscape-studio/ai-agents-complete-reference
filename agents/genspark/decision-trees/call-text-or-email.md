# Decision tree: Call Text Or Email

> Unofficial community reference, checked 2026-12-25. Original writing under the repository MIT licence. Genspark capabilities below are documented claims, not independent proof; unconfirmed items are marked NOT VERIFIED. In-product pricing and limits win over this page.

Choose the channel when Super Agent must contact someone.

```text
Does the matter need a live conversation to resolve?
|-- YES -> Yes: prepare a call script with identity disclosure and approval limits; confirm membership, phone setup and credits.
`-- NO  -> No: prefer email for anything needing a record, SMS only for short time-sensitive nudges with opt-out handling.
```

## Worked reading

Start at the question, answer honestly rather than aspirationally, and follow exactly one branch. If both branches feel true, the task is really two tasks: split it, route each half separately, and keep separate credit ceilings.

## Guardrail

Never let any channel agree prices, bookings or commitments beyond your written limit. Where a branch touches pricing, the dated snapshot in [pricing and limits](../pricing-and-limits.md) is a starting point and in-product pricing wins; Team figures remain NOT VERIFIED.
