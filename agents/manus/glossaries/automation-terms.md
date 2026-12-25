# Glossary: automation terms

> Unofficial community reference. Manus capabilities named here are documented claims checked 2026-12-25 (see [sources](../sources.md)); anything unconfirmed is marked NOT VERIFIED. Credit costs vary by task and no fixed per-task price is assumed.

## Terms

| Term | Meaning in Manus work |
|---|---|
| trigger | the event or schedule that starts an automation |
| cadence | how often a scheduled automation runs |
| silence rule | the requirement that a no-change run sends no message |
| action ceiling | the most an automation may do without human approval, for example draft but never send |
| kill switch | the known, tested way to stop an automation immediately |
| Mail Manus | documented email-triggered task surface; sender allowlists are essential |
| event-triggered workflow | automation started by an event rather than a clock |
| unused output | automation output nobody reads or acts on; a kill signal |

## Using this vocabulary

These terms exist so briefs, budgets and reviews mean the same thing to
everyone on the team. Automation design vocabulary only works if
the words are used consistently: a ceiling is a number in the brief, a gate is
placed before an irreversible action, and NOT VERIFIED is written wherever a
claim could not be confirmed from official or primary sources.

## Check

Every term maps to a field in the automation spec.

## Related

- [Manus overview](../README.md)
- [More in this category](README.md)
- [Safety and privacy](../safety-and-privacy.md)
