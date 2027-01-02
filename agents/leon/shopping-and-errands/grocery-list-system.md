# Leon — Grocery list system (shopping-and-errands)

[Leon overview](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

## Why this matters for Leon

Leon is open-source, self-hosted personal AI assistant with its own agent loop (MIT). This shopping-and-errands guide is written for that shape and ties directly to your benchmark interpretation work: use the documented surface, not a demo. Checked 2027-01-02; unconfirmed product claims are marked NOT VERIFIED.

## Inputs

- Your current benchmark interpretation setup and one recent real example
- The outcome you want, with a date and a cost or time ceiling
- What must never happen without your explicit approval

## Steps

1. Build the list from the meal plan.
2. Group by store section to cut time.
3. Mark substitutes you accept in advance.
4. Review the receipt against the list once.

## Approval gate

Spending, sending in your name, deleting data or changing accounts waits for your explicit yes. Specific caution: leon Desktop 2.0 is explicitly pre-alpha; interfaces and behaviour may change.

## Evidence of done

- The grocery list system artefact itself (list, table, log or test result), saved and dated
- Numbers measured on your own setup, not copied from a demo
- Open questions and NOT VERIFIED items named, with a review owner and date

## Limits

- Leon Desktop 2.0 is explicitly pre-alpha; interfaces and behaviour may change
- New 2.0 documentation is still being written; older guides mostly describe the previous version
- The Windows installer is currently unsigned and may trigger warnings
- Vendor claims are documented claims, not independent tests.
