#!/usr/bin/env python3
"""Pick agent references by keyword over type, limits and categories.

Usage: python3 pick_agent.py messaging
"""
import json, pathlib, sys
q = (sys.argv[1] if len(sys.argv) > 1 else "messaging").lower()
data = json.loads((pathlib.Path(__file__).parent.parent / "data/agents.json").read_text())
hits = [a for a in data["agents"] if q in json.dumps(a).lower()]
for a in hits:
    print(f"{a['name']} ({a['slug']}): {a['type']}")
print(f"{len(hits)} agent(s) match '{q}'")
