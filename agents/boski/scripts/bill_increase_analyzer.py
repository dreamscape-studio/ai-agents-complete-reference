#!/usr/bin/env python3
"""Compare two invoices line by line (CSV).

Original companion calculator for Boski money errands. Local, offline,
standard library only; it does not connect to Boski or any account.
Run with --help for usage.
"""
import argparse, csv
def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        return {r["item"]: float(r["amount"]) for r in csv.DictReader(f)}
def main():
    p = argparse.ArgumentParser(description="Diff two invoice CSVs with columns item,amount.")
    p.add_argument("old"); p.add_argument("new"); args = p.parse_args()
    old, new = load(args.old), load(args.new)
    for item in sorted(set(old) | set(new)):
        o, n = old.get(item, 0.0), new.get(item, 0.0)
        if o != n:
            tag = "NEW" if item not in old else ("GONE" if item not in new else "CHANGED")
            print(f"{tag} {item}: {o:.2f} -> {n:.2f} ({n-o:+.2f})")
    print(f"total: {sum(old.values()):.2f} -> {sum(new.values()):.2f} ({sum(new.values())-sum(old.values()):+.2f})")
if __name__ == "__main__": main()
