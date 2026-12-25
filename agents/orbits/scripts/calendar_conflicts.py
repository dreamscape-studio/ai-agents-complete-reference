#!/usr/bin/env python3
# Safe offline helper for Orbits households. Standard library only; no network, credentials or destructive actions.
"""Find overlapping events from name,start,end lines (HH:MM)."""
import argparse
def mins(s):
    h,m=map(int,s.split(":")); return h*60+m
def main():
    p=argparse.ArgumentParser(description="Detect calendar conflicts")
    p.add_argument("events",nargs="*",default=["School run,08:00,08:30","Dentist,08:15,09:00","Work,09:00,17:00"])
    a=p.parse_args(); ev=[]
    for e in a.events:
        n,s,t=e.split(","); ev.append((n,mins(s),mins(t)))
    ev.sort(key=lambda x:x[1]); found=False
    for i in range(len(ev)):
        for j in range(i+1,len(ev)):
            if ev[j][1]<ev[i][2]: print(f"CONFLICT: {ev[i][0]} overlaps {ev[j][0]}"); found=True
    if not found: print("No conflicts")
if __name__=="__main__": main()
