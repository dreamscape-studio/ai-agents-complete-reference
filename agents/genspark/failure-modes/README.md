# Genspark failure modes index

[Genspark reference](../README.md) | [All agents](../../README.md) | [Repository home](../../../README.md)

Unofficial, original, MIT-licensed failure modes library for Genspark, checked 2026-12-25. 10 items.

- [Long job stalls silently](long-job-stalls-silently.md) — A long job stalls without checkpoint updates; recover state, cost so far, and restart narrowly.
- [Deck text overflow failure](deck-text-overflow-failure.md) — Generated deck text overflows slides; shorten claims and re-check every slide visually.
- [Sheet formula error propagation](sheet-formula-error-propagation.md) — A formula error propagates through a reporting sheet; trace precedents and add checks.
- [Sources do not support claims](sources-do-not-support-claims.md) — Research citations fail to support the claims made; rewrite or remove unsupported sentences.
- [SecondBrain memory wrong](secondbrain-memory-wrong.md) — SecondBrain recalls a wrong fact into a deliverable; correct memory and audit affected outputs.
- [Credits drained by retries](credits-drained-by-retries.md) — Media retries drain credits; cap attempts, improve briefs, and review cost per accepted output.
- [Call did not happen failure](call-did-not-happen-failure.md) — A scheduled call never happens; check phone setup, credits, and consent before retrying.
- [Connector auth failure loop](connector-auth-failure-loop.md) — A connector repeatedly fails authentication; revoke, reconnect narrowly, and check scope.
- [Export missing source files](export-missing-source-files.md) — An export omits source files and citations; rebuild the pack with an inventory check.
- [Free quota exhausted surprise](free-quota-exhausted-surprise.md) — Free Quota runs out mid-week; reroute work and reset expectations with the team.
