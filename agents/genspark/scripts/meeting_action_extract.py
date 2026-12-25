#!/usr/bin/env python3
"""Extract action-item lines from meeting notes."""
import argparse,sys

import re
PAT=re.compile(r"(?i)\b(action|todo|owner|deadline|by \w+day)\b")
def main():
    p=argparse.ArgumentParser(description="Pull likely action lines from meeting notes, flagging missing owners/dates.")
    p.add_argument("file"); a=p.parse_args(); found=0
    for i,line in enumerate(open(a.file,encoding="utf-8"),1):
        if PAT.search(line):
            missing=[k for k in ("owner","deadline") if k not in line.lower()]
            print(f"{i}: {line.strip()}" + (f"  [missing: {', '.join(missing)}]" if missing else "")); found+=1
    print(f"action_lines={found}",file=sys.stderr)
if __name__=="__main__": main()
