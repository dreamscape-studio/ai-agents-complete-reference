#!/usr/bin/env python3
"""Weighted scoring for product options Doti researched. CSV: name,criterion columns scored 0-10."""
import argparse, csv
def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv_file")
    p.add_argument("--weights", help="comma list matching criterion columns, e.g. 3,2,1")
    a = p.parse_args()
    with open(a.csv_file, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    criteria = [c for c in rows[0] if c != "name"] if rows else []
    weights = [float(x) for x in a.weights.split(",")] if a.weights else [1.0]*len(criteria)
    if len(weights) != len(criteria):
        raise SystemExit(f"need {len(criteria)} weights for {criteria}")
    scored = []
    for row in rows:
        total = sum(float(row[c]) * w for c, w in zip(criteria, weights))
        scored.append((total, row["name"]))
    for total, name in sorted(scored, reverse=True):
        print(f"{total:6.1f}  {name}")
    print("Weights are your criteria ranking; set them before seeing Doti's pick.")
if __name__ == "__main__":
    main()
