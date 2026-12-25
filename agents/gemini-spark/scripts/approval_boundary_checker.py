#!/usr/bin/env python3
"""Flag brief text that mentions sending, buying, deleting, or sharing without an approval word. Safe, offline, standard-library only; read-only except printing. Part of the unofficial Gemini Spark reference (checked 2026-12-25); MIT licence."""
import argparse
def main():
 p=argparse.ArgumentParser(description='Flag risky verbs without approval wording');p.add_argument('file');a=p.parse_args()
 t=open(a.file).read().lower();risky=[w for w in ['send','buy','purchase','delete','share','submit','pay'] if w in t]
 guard=any(w in t for w in ['approve','confirm','ask me','ask first'])
 print('RISKY',','.join(risky) if risky else 'none','GUARD','yes' if guard else 'NO')
if __name__=='__main__': main()
