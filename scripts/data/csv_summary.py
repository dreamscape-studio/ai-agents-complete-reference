#!/usr/bin/env python3
# csv_summary.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 csv_summary.py FILE.csv
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
import argparse, csv
def main():
    p=argparse.ArgumentParser(description="Rows, columns, and empty-cell counts for a CSV.")
    p.add_argument("file"); a=p.parse_args()
    with open(a.file,newline="",encoding="utf-8-sig") as f:
        reader=csv.DictReader(f); rows=list(reader); fields=reader.fieldnames or []
    print(f"rows: {len(rows)}"); print(f"columns: {len(fields)}")
    for field in fields:
        empty=sum(1 for r in rows if not (r.get(field) or "").strip())
        print(f"{field}\tempty={empty}/{len(rows)}")
if __name__=="__main__": main()
