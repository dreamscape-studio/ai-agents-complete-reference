#!/usr/bin/env python3
"""Profile a CSV export: rows, columns, blanks and duplicate keys."""
import argparse,sys

import csv,collections
def main():
    p=argparse.ArgumentParser(description="Profile a CSV file before handing it to AI Sheets.")
    p.add_argument("file"); p.add_argument("--key",default="",help="key column name for duplicate detection")
    a=p.parse_args(); rows=list(csv.DictReader(open(a.file,newline="",encoding="utf-8")))
    cols=list(rows[0]) if rows else []
    print(f"rows={len(rows)} columns={len(cols)}")
    for c in cols: print(f"{c}: blanks={sum(1 for r in rows if not (r[c] or '').strip())}")
    if a.key:
        dup=[k for k,v in collections.Counter(r[a.key] for r in rows).items() if v>1]
        print(f"duplicate_keys={len(dup)} {dup[:10]}")
if __name__=="__main__": main()
