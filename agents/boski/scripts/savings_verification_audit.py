#!/usr/bin/env python3
"""Audit claimed savings against realised credits (CSV).

Original companion calculator for Boski money errands. Local, offline,
standard library only; it does not connect to Boski or any account.
Run with --help for usage.
"""
import argparse, csv
def main():
    p = argparse.ArgumentParser(description="Audit a savings CSV with columns errand,claimed,realised.")
    p.add_argument("csv_file"); args = p.parse_args()
    claimed = realised = 0.0
    with open(args.csv_file, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            c, r = float(row["claimed"]), float(row["realised"]); claimed += c; realised += r
            if r < c: print(f"UNREALISED {row['errand']}: claimed {c:.2f} realised {r:.2f} gap {c-r:.2f}")
    rate = realised / claimed * 100 if claimed else 0
    print(f"claimed={claimed:.2f} realised={realised:.2f} realisation_rate={rate:.1f}%")
if __name__ == "__main__": main()
