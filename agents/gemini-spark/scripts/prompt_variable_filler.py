#!/usr/bin/env python3
"""Fill {name} variables in a prompt template from key=value pairs. Safe, offline, standard-library only; read-only except printing. Part of the unofficial Gemini Spark reference (checked 2026-12-25); MIT licence."""
import argparse,re,sys
def main():
 p=argparse.ArgumentParser(description='Fill {variables} in a prompt template');p.add_argument('file');p.add_argument('pairs',nargs='*',help='key=value');a=p.parse_args()
 t=open(a.file).read();vals=dict(x.split('=',1) for x in a.pairs)
 missing=[v for v in re.findall(r'\{(\w+)\}',t) if v not in vals]
 if missing: print('MISSING',','.join(sorted(set(missing))));sys.exit(1)
 print(t.format(**vals))
if __name__=='__main__': main()
