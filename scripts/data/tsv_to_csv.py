#!/usr/bin/env python3
# tsv_to_csv.py
# Source: original (written for this reference collection; not collected from an external project)
# Author: ai-agents-complete-reference contributors
# Licence: MIT
# Source URL: none (original work)
# Usage: python3 tsv_to_csv.py FILE.tsv > out.csv
# Safety: local files only; sends nothing externally, deletes nothing, asks for no secrets.
import argparse, csv, sys
def main():
    p=argparse.ArgumentParser(description="Convert tab-separated values to CSV on stdout.")
    p.add_argument("file"); a=p.parse_args()
    with open(a.file,newline="",encoding="utf-8-sig") as f:
        rows=list(csv.reader(f,delimiter="\t"))
    csv.writer(sys.stdout).writerows(rows)
if __name__=="__main__": main()
