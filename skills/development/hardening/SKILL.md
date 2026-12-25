---
name: hardening
description: "Use when: Auditing production readiness across correctness, security, resilience, performance, and observability."
license: Apache-2.0
---

# Production Hardening Audit

- Source: victoralcazardev/skills (`hardening`)
- Author: Victor Alcazar (victoralcazardev)
- Licence: Apache-2.0
- Source URL: https://github.com/victoralcazardev/skills
- Adaptation: Clean English adaptation of the source skill for this reference collection; attribution and licence preserved. Consult the source repository for the original text and any bundled references or scripts.

## When to use

Auditing production readiness across correctness, security, resilience, performance, and observability.

## Inputs

System/repo, deployment shape, threat and traffic assumptions, SLOs if any.

## Steps

1. Map entry points, data flows, trust boundaries, and external dependencies.
2. Audit correctness and data integrity: transactions, idempotency, migrations, backups and restore.
3. Audit security: authn/authz, secrets handling, input validation, dependency and supply-chain risk.
4. Audit resilience: timeouts, retries with backoff and jitter, circuit breakers, queue backpressure, graceful degradation.
5. Audit performance with evidence: hot paths, query plans, caching, and load assumptions.
6. Audit observability: structured logs without PII, metrics, traces, alerts tied to user impact, runbooks.
7. Rank findings by risk and effort; separate must-fix before launch from follow-ups.

## Outputs

Risk-ranked findings with evidence, launch blockers, and a sequenced remediation plan.

## Limits and pitfalls

An audit is not a penetration test and does not prove absence of vulnerabilities. Mark unexamined areas as not assessed.
