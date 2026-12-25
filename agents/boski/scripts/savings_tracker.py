#!/usr/bin/env python3
"""Ledger separating claimed, promised and realised savings (CSV).

Original companion calculator for Boski money errands. Local, offline,
standard library only; it does not connect to Boski or any account.
Run with --help for usage.
"""
import argparse, csv, os, sys
FIELDS = ["date","errand","baseline","claimed","promised","realised","evidence"]
def load(path):
    if not os.path.exists(path): return []
    with open(path, newline="", encoding="utf-8") as f: return list(csv.DictReader(f))
def main():
    p = argparse.ArgumentParser(description="Track claimed, promised and realised savings in a CSV ledger.")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add", help="add a ledger row")
    a.add_argument("--file", default="savings.csv"); a.add_argument("--date", required=True)
    a.add_argument("--errand", required=True); a.add_argument("--baseline", default="")
    a.add_argument("--claimed", type=float, default=0); a.add_argument("--promised", type=float, default=0)
    a.add_argument("--realised", type=float, default=0); a.add_argument("--evidence", default="")
    t = sub.add_parser("total", help="show totals by state")
    t.add_argument("--file", default="savings.csv")
    args = p.parse_args()
    if args.cmd == "add":
        rows = load(args.file)
        rows.append({k: getattr(args, k) for k in FIELDS})
        with open(args.file, "w", newline="", encoding="utf-8") as f:
            wr = csv.DictWriter(f, fieldnames=FIELDS); wr.writeheader(); wr.writerows(rows)
        print(f"added row {len(rows)} to {args.file}")
    else:
        rows = load(args.file)
        for state in ("claimed","promised","realised"):
            print(state, round(sum(float(r[state] or 0) for r in rows), 2))
        unrealised = sum(float(r["promised"] or 0) - float(r["realised"] or 0) for r in rows)
        print("promised_not_yet_realised", round(unrealised, 2))
if __name__ == "__main__": main()
