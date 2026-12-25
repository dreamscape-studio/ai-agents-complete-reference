#!/usr/bin/env python3
"""Lint a Lindy prompt file for approval gate, constraints, evidence, fallback."""
import argparse,re,sys
CHECKS={"approval gate":r"approv|explicit yes|ask me before","constraints":r"budget|deadline|window|never|must not","evidence":r"evidence|confirmation|link|report back","fallback":r"if .*fail|fallback|stop and report|instead"}
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("file",nargs="?")
    a=p.parse_args(); text=open(a.file,encoding="utf-8").read() if a.file else sys.stdin.read()
    missing=[name for name,pat in CHECKS.items() if not re.search(pat,text,re.I)]
    for name in CHECKS: print(name,"MISSING" if name in missing else "present")
    return 1 if missing else 0
if __name__=="__main__": raise SystemExit(main())
