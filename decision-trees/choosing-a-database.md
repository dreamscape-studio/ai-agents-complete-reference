# Choosing a Database

## Start question

**What shape is your data and how will it be queried?**

## Branching questions

Work through each question in order. The branch that matches your situation tells you what to prioritise; note your answers in the worksheet at the end.

### 1. Data relationships?

- Strongly related, transactional data: relational database
- Flexible documents with varied fields: document store may fit
- Time-series or analytics loads have specialist options

### 2. Scale reality?

- Thousands of users rarely need exotic scale
- Measure expected reads, writes and data growth honestly

### 3. Consistency needs?

- Money and bookings demand transactions
- Feeds and counters tolerate eventual consistency

### 4. Team operations?

- Managed services trade money for sleep
- Backup, restore and migration tooling maturity

## Recommendation logic

- Start with the boring relational default unless evidence says otherwise
- Test restore before production data arrives
- Model queries first, storage second

## Red flags

- Choosing by benchmark blog posts
- No migration or backup plan
- Storing everything as JSON to avoid design

## Worksheet

Score each criterion from 1 (poor fit) to 5 (excellent fit) for each option you are comparing, weight what matters most, and keep the evidence next to the score.

| Criterion | Your situation | Weight (1-3) | Option A score | Option B score | Evidence / notes |
|---|---|---:|---:|---:|---|
| Data relationships |  |  |  |  |  |
| Scale reality |  |  |  |  |  |
| Consistency needs |  |  |  |  |  |
| Team operations |  |  |  |  |  |
| Overall fit |  |  |  |  |  |
| Total cost and effort |  |  |  |  |  |
