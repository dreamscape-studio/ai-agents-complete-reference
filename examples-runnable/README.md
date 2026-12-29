# Runnable examples

[Repository home](../README.md)

Working code over the structured data, not descriptions. Run any example directly, or run the test that executes all of them:

```bash
python3 examples-runnable/cheapest_agents.py
python3 examples-runnable/pick_agent.py messaging
python3 examples-runnable/catalog_stats.py
python3 examples-runnable/test_examples.py
```

- `cheapest_agents.py` — active agents whose lowest documented monthly price is $0 (free tier or free self-hosting), shut-down agents excluded.
- `pick_agent.py` — find agent references by keyword over type, limits and categories.
- `catalog_stats.py` — catalog totals by type.
- `test_examples.py` — executes every example and asserts sane output.

Data: [data/agents.json](../data/agents.json) and [catalog.json](../catalog.json), checked 2026-12-29, NOT VERIFIED where unconfirmed.
