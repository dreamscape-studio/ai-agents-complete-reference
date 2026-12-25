#!/usr/bin/env python3
"""Print catalog totals by type from ../catalog.json."""
import collections, json, pathlib
catalog = json.loads((pathlib.Path(__file__).parent.parent / "catalog.json").read_text())
for kind, n in collections.Counter(i["type"] for i in catalog["items"]).most_common():
    print(f"{kind:20} {n}")
print(f"{'total':20} {len(catalog['items'])}")
