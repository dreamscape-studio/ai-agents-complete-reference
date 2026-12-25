# Rubric: automation

> Unofficial community reference. Manus capabilities named here are documented claims checked 2026-12-25 (see [sources](../sources.md)); anything unconfirmed is marked NOT VERIFIED. Credit costs vary by task and no fixed per-task price is assumed.

## Scoring table

Score each criterion 0, 1 or 2. The result is scored automation review; a single zero on
a load-bearing criterion fails the whole, however polished the rest looks.

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| trigger precision | absent or asserted | present but partial | present with evidence |
| silence on no-change | absent or asserted | present but partial | present with evidence |
| action ceiling respected | absent or asserted | present but partial | present with evidence |
| output read and acted on | absent or asserted | present but partial | present with evidence |
| kill switch tested | absent or asserted | present but partial | present with evidence |

## Applying it

Score from the artefact itself, with the spec beside it. Manus summaries of
its own work are not evidence. Convert every 0 and 1 into a numbered revision
point with a location and a desired outcome, and cap the revision pass with
its own credit ceiling.

## Check

Unused output lowers the score to kill territory.

## Related

- [Manus overview](../README.md)
- [More in this category](README.md)
- [Safety and privacy](../safety-and-privacy.md)
