#!/usr/bin/env python3
# csv_to_json.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 csv_to_json.py FILE.csv > out.json
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
import argparse, csv, json, sys
def main():
    p=argparse.ArgumentParser(description="Convert a CSV file (header row) to a JSON array on stdout.")
    p.add_argument("file"); a=p.parse_args()
    with open(a.file,newline="",encoding="utf-8-sig") as f:
        rows=list(csv.DictReader(f))
    json.dump(rows,sys.stdout,ensure_ascii=False,indent=2); print()
if __name__=="__main__": main()
