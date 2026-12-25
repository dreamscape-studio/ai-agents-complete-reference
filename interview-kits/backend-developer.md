# Backend Developer Interview Kit

[← Interview kits index](README.md)

**Focus:** Designing reliable APIs and data models, handling failure, and operating services in production.

## Interview questions

1. Design an API for a booking system with limited seats. How do you prevent double-booking under concurrency?
2. Tell me about a production incident you owned. How did you find the cause?
3. When would you choose a queue over a direct call between services?
4. How do you evolve a database schema without downtime?
5. Describe your approach to authentication and authorisation in an API you built.
6. What do you log and monitor on day one of a new service?

## Evaluation criteria

- Data modelling and transaction thinking under concurrency
- Failure-mode awareness: retries, idempotency, partial outages
- Security basics applied without prompting
- Operational maturity: logging, metrics, rollback

## Practical tasks

1. Design and sketch the data model and endpoints for a library lending system, including overdue handling.
2. Debug a provided failing service scenario from logs and metrics, narrating hypotheses.

## Scoring guidance

Score each criterion from 1 (no evidence) to 5 (strong, specific evidence) independently before discussing as a panel. Require examples, not adjectives: a claim without a story scores at most 2.

Reward candidates who ask about scale, consistency needs, and failure consequences before choosing technology. Vague hand-waving about 'handling it in the database' is a red flag.

## Fairness checklist

- [ ] Same core questions and task for every candidate
- [ ] Adjustments offered for disability, caring duties, and scheduling
- [ ] Scores recorded before panel discussion
- [ ] Decision and feedback given within the promised timeframe
