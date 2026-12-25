#!/usr/bin/env python3
"""Check a call script for disclosure, limits and escalation."""
import argparse,sys

def main():
    p=argparse.ArgumentParser(description="Verify a Super Agent call script has identity, purpose, limits and escalation.")
    p.add_argument("file"); a=p.parse_args(); text=open(a.file,encoding="utf-8").read(); low=text.lower()
    checks={"identity":any(k in low for k in ("calling on behalf","this is","i am calling")),"purpose":"purpose" in low or "reason" in low,"approval_limit":any(k in low for k in ("must not agree","approval limit","never agree")),"objections":"objection" in low,"escalation":any(k in low for k in ("escalate","human","call back"))}
    for k,v in checks.items(): print(f"{k}: {'yes' if v else 'MISSING'}")
    print(f"words={len(text.split())} spoken_minutes~{len(text.split())/130:.1f}")
    sys.exit(0 if all(checks.values()) else 1)
if __name__=="__main__": main()
