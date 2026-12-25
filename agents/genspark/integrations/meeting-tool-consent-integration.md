# Meeting tool consent integration — Genspark

[Genspark reference](../README.md) | [integrations index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. Verify credits, plan benefits, model availability, and commercial-use terms in-product before relying on any step. Team pricing conflicted across official pages and is NOT VERIFIED here.

## When to use

Integrate meeting transcription with consent wording, storage, and summary distribution rules.

## Inputs

- meeting types
- consent text

## Steps

1. Decide the system of record first: when the two sides disagree, which one wins for the meeting consent configuration?
2. Authorise the connection as the named owner, not a shared or borrowed account.
3. Seed it with a small, checkable subset before opening the full history.
4. Watch the first week for duplicates, missing fields, and timezone drift in the meeting consent configuration.
5. Document the failure behaviour: what queues, what retries, and what a human must redo.

## Integration record

| Field | Entry |
|---|---|
| Systems connected |  |
| Data crossing, each direction |  |
| Scope granted | Read / write, exact objects |
| System of record |  |
| Owner and review date |  |
| Revocation path, tested |  |

## Approval gate

Confirm participant consent before meeting transcription or recording, and agree where the transcript and summary will be stored and who can read them.

## Evidence of completion

- The meeting consent configuration exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the meeting consent configuration were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final meeting consent configuration are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Transcription accuracy by language and accent is NOT VERIFIED here; check names and numbers against the recording.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
