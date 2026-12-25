#!/usr/bin/env python3
"""Total a CSV of date,vendor,amount receipts by vendor. Safe, offline, standard-library only; read-only except printing. Part of the unofficial Gemini Spark reference (checked 2026-12-25); MIT licence."""
import argparse,csv,collections
def main():
 p=argparse.ArgumentParser(description='Total receipts CSV date,vendor,amount');p.add_argument('file');a=p.parse_args()
 c=collections.defaultdict(float)
 for r in csv.DictReader(open(a.file)): c[r['vendor']]+=float(r['amount'])
 for k in sorted(c): print(k,round(c[k],2))
 print('TOTAL',round(sum(c.values()),2))
if __name__=='__main__': main()
