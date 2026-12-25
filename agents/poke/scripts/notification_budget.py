#!/usr/bin/env python3
"""Check proactive alert counts per Recipe against a daily noise budget."""
import argparse, csv

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file", help="CSV with recipe,alerts_per_day,acted_on_per_day")
    p.add_argument("--budget", type=int, default=10, help="max alerts/day total")
    a = p.parse_args()
    total = 0.0
    with open(a.file, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            alerts = float(row["alerts_per_day"]); acted = float(row["acted_on_per_day"])
            total += alerts
            verdict = "CUT OR BATCH" if acted == 0 and alerts > 0 else "keep"
            print(f"{row['recipe']}: {alerts:g}/day, acted on {acted:g} [{verdict}]")
    print(f"total {total:g}/day vs budget {a.budget}: " +
          ("OVER BUDGET" if total > a.budget else "within budget"))

if __name__ == "__main__": main()
