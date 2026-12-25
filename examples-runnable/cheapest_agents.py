#!/usr/bin/env python3
"""Rank agents whose dated pricing snapshot mentions a free tier or $0.

Reads ../data/agents.json. A snapshot mention is not a promise: confirm on
the official pricing page before paying. NOT VERIFIED stays visible.
"""
import json, pathlib
data = json.loads((pathlib.Path(__file__).parent.parent / "data/agents.json").read_text())
for a in data["agents"]:
    text = "; ".join(a["pricing_snapshot"])
    if "$0" in text or "free" in text.lower():
        print(f"{a['name']}: {text[:140]}")
