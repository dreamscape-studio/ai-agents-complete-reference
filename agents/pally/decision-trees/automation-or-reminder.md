# Pally — Automation or Simple Reminder

[Pally overview](../README.md) | [Decision Trees](README.md)

> Unofficial community reference, checked 2026-12-25. Not affiliated with Pally. Documented capabilities are vendor claims, not independently verified performance. Anything unconfirmed is marked NOT VERIFIED; official sources win on conflict. See [sources](../sources.md).

Match mechanism to event type.

## Questions, in order

1. **Does a detectable event trigger it?**
   - Yes: continue to the next question.
   - No: stop here; fix this first or choose the safer route.
2. **Must it fire while you are offline?**
   - Yes: continue to the next question.
   - No: stop here; fix this first or choose the safer route.
3. **Could it spam if the event flaps?**
   - Yes: continue to the next question.
   - No: stop here; fix this first or choose the safer route.
4. **Does it need an expiry and cooldown?**
   - Yes: continue to the next question.
   - No: stop here; fix this first or choose the safer route.

## Reading the result

- All yes: proceed, with the approval gate and evidence requirement still in force.
- Any no: the first no is your answer. Do not average it away with later yeses.
- Unsure counts as no for money, other people's data and irreversible actions.

## Evidence either way

The lightest mechanism that works. Record the decision and date in the thread so future-you can see why.

## Pally-specific note

Persistent memory of people, plans and details is documented, and the privacy policy states data may train or evaluate Pally models unless you opt out, with Google data excluded from generalised training. Memory is a convenience and an exposure; audit both.

## Watch out

Automations for one-off tasks.

---

Original writing for this reference under the repository MIT licence. Product names belong to their owners; no affiliation or endorsement is implied.
