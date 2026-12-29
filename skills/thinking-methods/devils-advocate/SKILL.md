---
name: devils-advocate
description: "Before committing to a decision, argue the strongest possible case against it: dismantle its assumptions, steel-man the alternatives, and only proceed if the choice survives."
license: MIT
---

# Devil's Advocate

Original wording of a well-known method; no third-party text copied.

## When to use
- Before an expensive or hard-to-reverse commitment: architecture, vendor, pricing, hiring, public promise.
- When everyone in the room agrees quickly — fast consensus usually means untested assumptions.
- Not for: reversible small choices, or after the decision is already executed; then use a retrospective instead.

## Steps
1. **State the decision and its price.** One sentence for the choice, one for what it costs to be wrong.
2. **Extract the assumptions.** List everything that must be true for this to work: users, costs, timelines, dependencies, behavior. Mark which are untested.
3. **Attack each assumption.** For the untested ones, write the most plausible way each turns out false, with evidence you could check now.
4. **Steel-man two alternatives.** Build the strongest honest case for at least two other options, including doing nothing.
5. **Verdict.** The chosen option must beat the alternatives on stated criteria, or the decision goes back. Record what evidence would change the verdict.

## Output
Challenge memo: decision, assumption list with tested/untested marks, strongest counter-case, two steel-manned alternatives, verdict and the evidence that would flip it.

## Limits
- The role is adversarial by design; separate the argument from the person who proposed the decision.
- It challenges choices, it does not make them; the owner still decides and owns the outcome.
