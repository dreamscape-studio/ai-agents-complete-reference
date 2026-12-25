#!/usr/bin/env python3
"""Validate a JSON task brief before sending it to Super Agent."""
import argparse,sys

import json
REQ={"deliverable":str,"audience":str,"deadline":str,"credit_ceiling":(int,float),"approval_gate":str,"evidence_of_done":str}
def main():
    p=argparse.ArgumentParser(description="Validate required fields in a JSON Genspark task brief.")
    p.add_argument("file"); a=p.parse_args(); data=json.load(open(a.file,encoding="utf-8")); bad=0
    for field,types in REQ.items():
        ok=isinstance(data.get(field),types) and str(data.get(field)).strip()!=""
        print(f"{field}: {'ok' if ok else 'MISSING/WRONG TYPE'}"); bad+=0 if ok else 1
    sys.exit(1 if bad else 0)
if __name__=="__main__": main()
