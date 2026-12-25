#!/usr/bin/env python3
"""Find same-day overlapping events from a CSV of date,start,end,title. Safe, offline, standard-library only; read-only except printing. Part of the unofficial Gemini Spark reference (checked 2026-12-25); MIT licence."""
import argparse,csv,itertools
def main():
 p=argparse.ArgumentParser(description='Find calendar conflicts in CSV date,start,end,title');p.add_argument('file');a=p.parse_args()
 rows=list(csv.DictReader(open(a.file)))
 for x,y in itertools.combinations(rows,2):
  if x['date']==y['date'] and x['start']<y['end'] and y['start']<x['end']: print('CONFLICT',x['date'],x['title'],'<>',y['title'])
if __name__=='__main__': main()
