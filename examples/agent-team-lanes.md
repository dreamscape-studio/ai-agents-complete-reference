# Worked example: running an agent team in lanes with review

A common problem: a large agent team produces a huge volume of registration, indexing, and paper reviews, while the product itself does not move.

## What actually happened (with numbers)
A team of 12 agents worked for days in registration, indexing, and review-of-index chains, until the knowledge files reached roughly 940 files, while the actually merged product code was under 300 scaffold lines. Volume was not progress.

## The conversion that worked
1. **Stop the paper work immediately:** no new registration, indexing, or review-of-index tasks; pulses never generate paper tasks.
2. **Large parallel implementation lanes:** one lane per agent with exclusive file ownership (core, connectors, relay, languages, knowledge UI, app shell...).
3. **One delivery standard:** code + tests + run instructions with measured results + mobile screenshots for interfaces + an explicit NOT TESTED list. Documentary-only delivery is returned.
4. **A non-author reviewer** runs the tests personally or inspects the screenshots; reading alone is not review.
5. **One integration gate:** the lead merges into the single tree after reviewer acceptance and tests running inside the tree, and no task is marked done before merge and testing.
6. **Alternative lanes for those who do not write code:** experience design and visual review, instead of idling them or giving them indexing.
7. **Teach while reviewing:** every numbered defect explains the problem, why it matters, and the correct pattern, then a recheck.

## Result
On the first morning after the conversion, the first five real lanes were merged with passing tests inside the tree (core, integration tools, languages, connectors, relay), the product code grew from hundreds of lines to thousands, and every lane immediately took its next slice.

## The lesson
Agent count multiplies work volume, not necessarily progress. Progress comes from: independent lanes, clear ownership, independent evidence-based review, and frequent merging into one tree. The real bottleneck is merging and verification, not writing code.
