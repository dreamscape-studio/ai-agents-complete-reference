#!/usr/bin/env python3
"""Run every runnable example and assert it produces sane output."""
import subprocess, sys, pathlib
here = pathlib.Path(__file__).parent
checks = [("cheapest_agents.py", []), ("pick_agent.py", ["messaging"]), ("catalog_stats.py", [])]
for name, args in checks:
    out = subprocess.run([sys.executable, str(here / name), *args], capture_output=True, text=True)
    assert out.returncode == 0, (name, out.stderr)
    assert out.stdout.strip(), name
    print(f"PASS {name}: {len(out.stdout.splitlines())} lines")
print("ALL EXAMPLES PASS")
