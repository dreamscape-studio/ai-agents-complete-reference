#!/usr/bin/env python3
"""Check HH:MM against quiet hours START END (HH:MM), overnight aware.
Exit 1 if inside quiet hours."""
import argparse, sys
def mins(s):
    h,m=s.split(":"); return int(h)*60+int(m)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("time"); p.add_argument("start"); p.add_argument("end")
    a=p.parse_args(); t,s,e=mins(a.time),mins(a.start),mins(a.end)
    inside=(s<=t<e) if s<e else (t>=s or t<e)
    print("inside quiet hours" if inside else "outside quiet hours")
    return 1 if inside else 0
if __name__=="__main__": sys.exit(main())
