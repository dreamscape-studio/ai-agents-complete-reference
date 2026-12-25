#!/usr/bin/env python3
"""Days from today (or --from) to a deadline date. Safe, offline, standard-library only; read-only except printing. Part of the unofficial Gemini Spark reference (checked 2026-12-25); MIT licence."""
import argparse,datetime
def main():
 p=argparse.ArgumentParser(description='Days until a deadline');p.add_argument('deadline');p.add_argument('--from',dest='frm',default=None);a=p.parse_args()
 d=datetime.date.fromisoformat(a.deadline);f=datetime.date.fromisoformat(a.frm) if a.frm else datetime.date.today()
 print((d-f).days,'days')
if __name__=='__main__': main()
