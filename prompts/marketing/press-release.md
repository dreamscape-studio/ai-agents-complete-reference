# Press Release

**Category:** Marketing

## Purpose

Announce news journalists can verify and quote.

## Prompt

Copy everything in the block below, then replace each `[PLACEHOLDER]`
with your own details (see Variables).

```text
Write a press release announcing [NEWS] from [ORGANISATION] on [DATE]. Follow standard structure: headline, dateline, lead paragraph answering who what when where why, supporting detail, a quote from [SPOKESPERSON] that adds information, boilerplate, and media contact placeholder. No hype adjectives; every claim must be checkable.

How to work:
1. Name the single audience and single action this piece must produce.
2. Lead with the customer's outcome, then proof, then the offer.
3. Make every claim checkable; cut superlatives that cannot be supported.

Output format:
A journalist-ready release with verifiable claims only.

Quality checks before you finish:
- The message matches the channel and the page or step it sends people to.
- There is one call to action, repeated consistently.
- Success is defined as a measurable number before launch.

Constraints:
- Respect platform rules and advertising law: no misleading claims, fake urgency, or undisclosed sponsorship.
- If essential information is missing, ask for it or state your assumption explicitly instead of inventing facts.
```

## Variables

| Placeholder | What to put in it |
|---|---|
| `[NEWS]` | the announcement |
| `[ORGANISATION]` | who is announcing |
| `[DATE]` | release date |
| `[SPOKESPERSON]` | who is quoted |

## Expected output

A journalist-ready release with verifiable claims only.

## Tips and variants

- If it is not news to anyone outside the company, it is a blog post, not a release.
- Variant: ask for three angles (pain, outcome, proof) and test them against each other rather than polishing one guess.
