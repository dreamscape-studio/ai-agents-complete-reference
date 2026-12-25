#!/usr/bin/env python3
"""Lint a Genspark prompt for placeholders, gates and source rules."""
import argparse,sys

def main():
    p=argparse.ArgumentParser(description="Check a prompt file for placeholders, approval gate, credit ceiling and source rule.")
    p.add_argument("file"); a=p.parse_args(); text=open(a.file,encoding="utf-8").read(); low=text.lower()
    checks={"placeholders_left":"[" in text,"approval_gate":any(k in low for k in ("approval","approve","do not send","wait for")),"credit_ceiling":"credit" in low,"source_rule":any(k in low for k in ("source","not verified","cite")),"audience":any(k in low for k in ("audience","reader","deadline"))}
    for k,v in checks.items(): print(f"{k}: {'yes' if v else 'NO'}")
    print("verdict:", "ready" if all(v for k,v in checks.items() if k!="placeholders_left") and not checks["placeholders_left"] else "revise")
if __name__=="__main__": main()
