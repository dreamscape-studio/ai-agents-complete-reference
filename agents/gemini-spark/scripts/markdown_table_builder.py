#!/usr/bin/env python3
"""Build a markdown table from comma-separated rows. Safe, offline, standard-library only; read-only except printing. Part of the unofficial Gemini Spark reference (checked 2026-12-25); MIT licence."""
import argparse
def main():
 p=argparse.ArgumentParser(description='Build markdown table from CSV-like rows');p.add_argument('rows',nargs='+',help='comma-separated row');a=p.parse_args()
 rows=[r.split(',') for r in a.rows];print('| '+' | '.join(rows[0])+' |');print('|'+'---|'*len(rows[0]))
 for r in rows[1:]: print('| '+' | '.join(r)+' |')
if __name__=='__main__': main()
