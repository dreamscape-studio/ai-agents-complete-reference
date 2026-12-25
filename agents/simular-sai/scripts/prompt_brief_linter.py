#!/usr/bin/env python3
"""Check a Sai brief text file for outcome, machine, source, destination, boundary and evidence.

Safe local helper for Simular Sai planning: standard library only, no network,
no credentials, no destructive actions. Unofficial; checked 2026-12-25.
"""
import argparse

def main():
    p = argparse.ArgumentParser(description='Check a Sai brief text file for outcome, machine, source, destination, boundary and evidence.')
    p.add_argument('text_file')
    a = p.parse_args()
    t=open(a.text_file,encoding='utf-8').read().lower()
    checks={'outcome':['outcome','produce','build','create'],'machine':['machine','cloud','byod','mac','windows'],'sources':['source','open','review','from'],'destination':['save','destination','into','file'],'approval boundary':['approval','draft only','do not send','stop before'],'evidence':['source values','links','change list','evidence']}
    for k,words in checks.items(): print(('OK  ' if any(w in t for w in words) else 'MISS')+' '+k)

if __name__ == "__main__":
    main()
