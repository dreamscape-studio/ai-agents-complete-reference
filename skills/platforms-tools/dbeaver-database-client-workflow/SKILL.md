---
name: dbeaver-database-client-workflow
description: "Use when: database work through DBeaver Database Client Workflow is needed, using ER diagrams, data transfer, SQL editor, and connection profiles."
license: MIT
---

# DBeaver Database Client Workflow

Category: platforms-tools

## When to use

Database work through DBeaver Database Client Workflow is needed, using ER diagrams, data transfer, SQL editor, and connection profiles.

## Inputs

Connection details from a secure source, database name, the question or change required, and environment (dev, staging, production).

## Steps

1. Connect with the least-privileged account that can do the job and confirm which environment you are on.
2. Explore schema and row counts first using ER diagrams, data transfer, SQL editor, and connection profiles before running any query that changes data.
3. Write queries with explicit columns, filters, and limits; preview affected rows with a SELECT before UPDATE or DELETE.
4. Wrap multi-statement changes in a transaction and keep a rollback or backup path ready.
5. Check execution plans for slow queries instead of guessing at indexes.
6. Export or screenshot results with the query text so the work is reproducible.

## Outputs

Verified query results or applied changes with the exact SQL recorded and environment confirmed.

## Limits and pitfalls

Production databases punish typos: never run unfiltered updates, keep credentials in a vault rather than connection strings in files, and test schema changes on a copy first.
