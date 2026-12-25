# Troubleshooting: mail trigger overreach

> Unofficial community reference. Manus capabilities named here are documented claims checked 2026-12-25 (see [sources](../sources.md)); anything unconfirmed is marked NOT VERIFIED. Credit costs vary by task and no fixed per-task price is assumed.

## Symptoms

Tasks starting from unexpected senders or wording; shrink allowlist, restore draft-only, audit what ran.

## Diagnose before spending more

1. Stop or pause the run if credits are still burning; diagnosis is cheaper
   than continued drift.
2. Inspect the last stage artefact, not the progress summary. Locate where
   output first diverged from the brief.
3. Classify the cause: brief ambiguity, scope drift, source quality, connector
   scope, or a capability claim that did not hold on this task.
4. Salvage usable partial output before any restart.

## Fix

Contained trigger rules. Restart smaller, with the failure
point turned into a checkpoint, a tighter ceiling and the missing boundary
written into the brief. Record the incident and the rule changed so the same
failure cannot recur silently.

## Check

Allowlist membership decides, not message wording.

## Related

- [Manus overview](../README.md)
- [More in this category](README.md)
- [Safety and privacy](../safety-and-privacy.md)
