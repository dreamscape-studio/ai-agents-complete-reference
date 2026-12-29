---
name: operations-bottleneck-diagnosis
description: "Use to find the constraint limiting throughput in an operation."
license: MIT
---

# Operations Bottleneck Diagnosis

## When to use

Use to find the constraint limiting throughput in an operation.

## Inputs

- Process steps
- cycle times
- queue sizes
- demand rate
- If a key input is missing, ask for it or state the assumption you are using; do not silently invent it.

## Steps

1. Map the process and measure cycle time and queue at each step.
2. Identify the step whose capacity caps total output.
3. Check whether the constraint is machine, person, policy, or supply.
4. Exploit the constraint first: never let it starve or do rework.
5. Only then propose capacity investment, with expected gain.

## Output

A bottleneck diagnosis with constraint evidence and sequenced fixes.

## Quality checks

- Constraint identified from data, not opinion.
- Exploitation before investment.
- Expected gain quantified.

## Limits

- This skill organises analysis and preparation; it is not legal, tax, or regulatory advice. Get qualified professional advice before signing contracts, franchising, hiring or firing decisions, or regulated commitments.
- Do not invent market data, customer evidence, or financial figures. Label every number as sourced, estimated, or assumed, and state what is unknown.
- Verify current prices, laws, platform rules, and competitor facts against primary sources before acting on them.
