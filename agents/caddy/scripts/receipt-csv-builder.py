#!/usr/bin/env python3
"""Build expense CSV from 'date,merchant,amount,category' lines with validation. Original MIT-licensed helper for the Caddy reference; stdlib only, no network."""
import argparse,csv,sys
def main():
    p=argparse.ArgumentParser(description="Validate and re-emit receipt CSV (date,merchant,amount,category).")
    p.parse_args(); w=csv.writer(sys.stdout); w.writerow(["date","merchant","amount","category"])
    for row in csv.reader(sys.stdin):
        if len(row)!=4: print(f"# skipped malformed: {row}",file=sys.stderr); continue
        float(row[2]); w.writerow([c.strip() for c in row])
    return 0
if __name__=="__main__": raise SystemExit(main())
