---
name: solidity-contract-security-review
description: "Use when: Smart contract handles value and needs pre-deploy review."
license: MIT
---

# Solidity Contract Security Review

Category: languages

## When to use

Smart contract handles value and needs pre-deploy review. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Contract source
- Value flows
- Upgrade mechanism

## Steps

1. Check reentrancy: state updates before external calls, use guards.
2. Audit access control on every state-changing function.
3. Use OpenZeppelin audited primitives instead of hand-rolled tokens.
4. Test with Foundry fuzz and invariant campaigns.
5. Verify oracle price staleness and manipulation resistance.
6. Plan upgrade keys, timelocks and pause mechanism before launch.

## Outputs

- Reviewed contract with fuzz evidence and key plan.

## Limits and pitfalls

- Audits reduce risk; deployed bytecode is immutable and unforgiving.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
