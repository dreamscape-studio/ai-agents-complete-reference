---
name: supabase-developer
description: "Use when: Building with Supabase: PostgreSQL, authentication, Row Level Security, Storage, Edge Functions, and Realtime."
license: MIT
---

# Supabase Developer

- Source: greedychipmunk/agent-skills (`supabase-developer`)
- Author: Dawson Blackhouse (greedychipmunk)
- Licence: MIT
- Source URL: https://github.com/greedychipmunk/agent-skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

Building with Supabase: PostgreSQL, authentication, Row Level Security, Storage, Edge Functions, and Realtime.

## Inputs

Project schema, auth model, access rules per table, storage/realtime needs.

## Steps

1. Model tables with keys and constraints in Postgres first; treat the API as generated from the schema.
2. Enable Row Level Security on every exposed table and write policies per operation and role.
3. Test policies as anon, authenticated owner, and other user; verify denial cases, not only success.
4. Use service-role keys only on the server; never ship them to clients.
5. Design Storage buckets with policies matching table access rules.
6. Add migrations as code and verify realtime subscriptions respect RLS.

## Outputs

Schema and RLS policies, auth/storage design, migration files, and policy test evidence.

## Limits and pitfalls

RLS disabled on an exposed table is a data leak. Do not claim policies were tested against a live project unless they were.
