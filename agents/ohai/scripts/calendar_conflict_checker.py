#!/usr/bin/env python3
"""Find overlaps in a simple CSV: person,start,end,title (ISO datetimes).
Example: calendar_conflict_checker.py events.csv
"""
import argparse,csv
from datetime import datetime
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("csvfile"); a=p.parse_args()
    rows=[]
    with open(a.csvfile,newline="",encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rows.append((r["person"],datetime.fromisoformat(r["start"]),datetime.fromisoformat(r["end"]),r["title"]))
    rows.sort(); found=0
    for i in range(len(rows)):
        for j in range(i+1,len(rows)):
            p1,s1,e1,t1=rows[i]; p2,s2,e2,t2=rows[j]
            if p1==p2 and s1<e2 and s2<e1:
                print(f"CLASH {p1}: {t1} ({s1}-{e1}) vs {t2} ({s2}-{e2})"); found+=1
    print(f"{found} clash(es) in {len(rows)} events")
if __name__=="__main__": main()
