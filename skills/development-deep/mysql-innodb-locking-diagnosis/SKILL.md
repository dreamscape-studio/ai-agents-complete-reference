---
name: mysql-innodb-locking-diagnosis
description: "Use when: MySQL deadlocks and lock waits in production."
license: MIT
---

# MySQL Innodb Locking Diagnosis

Category: databases

## When to use

MySQL deadlocks and lock waits in production. Use this skill when the work needs the specific tools and practices of this stack rather than generic advice.

## Inputs

- Error log
- Transaction patterns
- Isolation level

## Steps

1. Read SHOW ENGINE INNODB STATUS latest deadlock section.
2. Enable innodb_print_all_deadlocks temporarily for patterns.
3. Shorten transactions and lock rows in consistent order.
4. Add indexes so updates lock fewer rows via range scans.
5. Use performance_schema data_lock_waits for live diagnosis.
6. Retry deadlock victims in application with backoff.

## Outputs

- Deadlock root cause with retry handling.

## Limits and pitfalls

- Gap locks under REPEATABLE READ surprise range updates.
- Verify versions against the project's pinned toolchain before applying version-specific advice.
