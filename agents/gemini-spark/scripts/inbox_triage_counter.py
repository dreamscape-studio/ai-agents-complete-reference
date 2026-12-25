#!/usr/bin/env python3
"""Count CSV rows by sender domain for newsletter declutter planning. Safe, offline, standard-library only; read-only except printing. Part of the unofficial Gemini Spark reference (checked 2026-12-25); MIT licence."""
import argparse,csv,collections
def main():
 p=argparse.ArgumentParser(description='Count mail CSV rows by sender domain');p.add_argument('file');p.add_argument('--column',default='sender');a=p.parse_args()
 c=collections.Counter()
 for row in csv.DictReader(open(a.file)):
  v=(row.get(a.column) or '').strip();c[v.split('@')[-1].lower() if '@' in v else v]+=1
 for k,n in c.most_common(): print(n,k)
if __name__=='__main__': main()
