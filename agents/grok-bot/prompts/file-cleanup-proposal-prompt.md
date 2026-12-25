# File cleanup proposal prompt — Grok Bot

[Grok Bot reference](../README.md) | [prompts index](README.md) | [Capabilities](../capabilities.md) | [Pricing and limits](../pricing-and-limits.md) | [Safety and privacy](../safety-and-privacy.md) | [Sources](../sources.md)

> Unofficial, original, MIT-licensed guidance checked 2026-12-25. All personal Bots share one persistent cloud computer, files, and sign-ins; separate Bots are not a security boundary. Verify tier, usage pool, and connector behaviour in-product before relying on any step.

## When to use

Ask for a cleanup proposal with paths, ages, and sizes, deleting nothing.

## Copy-ready prompt

> Ask for a cleanup proposal with paths, ages, and sizes, deleting nothing.

## Inputs

- folder tree
- age thresholds

## Steps

1. Check the scope line first: whose data, what date window, which audience.
2. Ask for the cleanup proposal list in the stated structure so gaps are visible, not smoothed over.
3. Challenge one claim at random against its source; if it fails, re-ask with tighter bounds.
4. Keep anything external behind the approval gate below, however good the draft reads.
5. Note the cost or usage of the ask if your plan meters it.

## Approval gate

Export or back up files from the cloud computer before deletion, and confirm the exact paths. A Bot with terminal access can remove more than the file you named if the instruction is loose.

## Evidence of completion

- The cleanup proposal list exists, is dated, and names its owner and reviewer.
- Sources for every date, amount, and name in the cleanup proposal list were opened and checked, not trusted from a summary.
- The instruction used, its inputs, and the final cleanup proposal list are filed together so the run can be reproduced or audited.
- Any correction made during review is recorded as an instruction or scope change, not only as an edited output.

## Limits and NOT VERIFIED

- Recovery of deleted cloud-computer files and retention after cancellation are NOT VERIFIED here; keep your own backups.
- Capability, pricing, and limit statements here reflect sources checked 2026-12-25; where this page and official or in-product sources conflict, the official source wins.
- Anything about current plan gating, regional availability, or exact allowances that is not stated above should be treated as NOT VERIFIED until checked in-product.
