#!/usr/bin/env python3
"""Check planned concurrent tasks against the 15-task cap. Safe, offline, standard-library only; read-only except printing. Part of the unofficial Gemini Spark reference (checked 2026-12-25); MIT licence."""
import argparse
def main():
 p=argparse.ArgumentParser(description='Check concurrent tasks vs documented 15 cap');p.add_argument('planned',type=int);p.add_argument('--cap',type=int,default=15);a=p.parse_args()
 print('OK headroom',a.cap-a.planned) if a.planned<=a.cap else print('OVER CAP by',a.planned-a.cap)
if __name__=='__main__': main()
