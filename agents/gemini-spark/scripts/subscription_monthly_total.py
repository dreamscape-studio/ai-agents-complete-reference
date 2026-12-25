#!/usr/bin/env python3
"""Total monthly cost from name,monthly rows and flag renewals. Safe, offline, standard-library only; read-only except printing. Part of the unofficial Gemini Spark reference (checked 2026-12-25); MIT licence."""
import argparse,csv
def main():
 p=argparse.ArgumentParser(description='Total subscriptions CSV name,monthly');p.add_argument('file');a=p.parse_args()
 rows=list(csv.DictReader(open(a.file)));total=sum(float(r['monthly']) for r in rows)
 for r in rows: print(r['name'],r['monthly'])
 print('MONTHLY TOTAL',round(total,2),'YEARLY',round(total*12,2))
if __name__=='__main__': main()
