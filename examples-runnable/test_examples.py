#!/usr/bin/env python3
"""Run every runnable example and assert content, not just exit codes."""
import json, subprocess, sys, pathlib
here = pathlib.Path(__file__).parent
root = here.parent

def run(name, *args):
    out = subprocess.run([sys.executable, str(here / name), *args],
                         capture_output=True, text=True, timeout=60)
    assert out.returncode == 0, (name, out.stderr)
    assert out.stdout.strip(), name
    return out.stdout

pricing = json.loads((root / "data/api/pricing.json").read_text())
expected = [a for a in pricing["agents"]
            if a["lowest_documented_monthly_usd"] == 0 and a["slug"] != "ollie"]
out = run("cheapest_agents.py")
rows = [ln for ln in out.splitlines()[1:] if "$0 lowest" in ln]
assert len(rows) == len(expected), (len(rows), len(expected))
assert "Ollie:" not in out and "Ask Proxy:" not in out and "Doti:" not in out
print(f"PASS cheapest_agents.py: {len(rows)} agents at documented $0")

out = run("pick_agent.py", "messaging")
print(f"PASS pick_agent.py: {len(out.splitlines())} lines")

catalog = json.loads((root / "catalog.json").read_text())
out = run("catalog_stats.py")
assert f"{len(catalog['items']):,}" in out or str(len(catalog["items"])) in out, out
print("PASS catalog_stats.py: total matches catalog.json")
print("ALL EXAMPLES PASS")
