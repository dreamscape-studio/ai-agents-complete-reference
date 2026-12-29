---
name: inversion
description: Instead of asking how to succeed, ask how to guarantee failure, list those causes, and then systematically avoid or remove each one.
license: MIT
---

# Inversion

Original wording of a well-known method; no third-party text copied.

## When to use
- Planning anything where the failure modes are clearer than the success path.
- When forward planning keeps producing vague optimism.
- Not for: replacing forward planning entirely; inversion complements it, it does not substitute goals and steps.

## Steps
1. **State the goal plainly.** One sentence, measurable if possible.
2. **Flip it.** Ask: what would guarantee the opposite outcome? Brainstorm causes without filtering: neglect, delay, wrong audience, silent breakage, cost creep.
3. **Rank the killers.** Which causes are both likely and fatal? Those get attention first.
4. **Invert each killer into a guard.** Every cause becomes a concrete avoidance: a check, a limit, an owner, an alarm, a deadline with teeth.
5. **Fold guards into the plan.** The forward plan now carries explicit anti-failure measures, each traceable to a named cause.

## Output
Inversion list: guaranteed-failure causes ranked, each paired with its guard, and the updated forward plan carrying those guards.

## Limits
- Avoiding failure is necessary, not sufficient; a plan can avoid every killer and still aim at nothing.
- Keep the list honest: causes you refuse to write down are the ones that bite.
