---
name: cobol-mainframe-modernization
description: "Use when: COBOL batch system understanding and incremental modernisation."
license: MIT
---

# COBOL Mainframe Modernization

Category: languages

## When to use

COBOL batch system understanding and incremental modernisation. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Programs
- Copybooks
- Batch schedule
- Data files

## Steps

1. Inventory programs, JCL jobs and file dependencies.
2. Characterise outputs with golden file comparisons.
3. Extract business rules documentation from paragraph flow.
4. Wrap with APIs via CICS or batch interfaces before rewriting.
5. Migrate data files VSAM to relational with reconciliation.
6. Parallel run old and new comparing outputs per cycle.

## Outputs

- Modernisation roadmap with parallel-run proof.

## Limits and pitfalls

- Undocumented batch dependencies break month-end first.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
